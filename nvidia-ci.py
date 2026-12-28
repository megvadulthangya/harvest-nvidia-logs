#!/usr/bin/env python3
"""
nvidia-ci
=========

One-stop orchestrator for building and harvesting NVIDIA driver
branches across multiple Manjaro kernels.

Phases (each independently runnable via --phase, or all via --all):

  discover   Resolve an input URL into a concrete list of source
             repositories to clone.
  clone      git clone each discovered repository.
  inspect    Parse every PKGBUILD, build a structured build plan, and
             determine the DKMS multiplicity of each utils package.
  eol        Cross-check every discovered package against the Manjaro
             repositories (pacman -Ss) to spot EOL / stale packages.
  build      Execute the build plan (utils + kernel modules) in the
             correct order, handling simple and complex (dual-DKMS)
             branches.  Kernels that do not exist in the Manjaro
             repositories are skipped automatically.
  harvest    Invoke `harvest-nvidia-logs` on the resulting build tree.
  publish    Push README.md + history/ to the results branch.
             ONLY runs when --publish is given.

Designed to run both inside GitHub Actions and on a local workstation.
Nothing is pushed unless --publish is explicitly set.

SOURCE URL FORMATS
==================

  <url>.git              → single repository (flat or kernel module repo)
  <host>                 → global search across the platform instance
  <host>/<group>         → scoped search (org / user / group)

Concrete examples:

  https://code.manjaro.org/packages/PKGBUILDs.git
        → flat repository (all PKGBUILDs live inside, as subdirs)

  https://code.manjaro.org/packages
        → Forgejo org listing (packages/PKGBUILDs, packages/nvidia-*)

  https://gitlab.manjaro.org
        → GitLab global project search: all projects whose name
          matches "nvidia" anywhere on the instance

  https://gitlab.manjaro.org/packages
        → GitLab group listing (with include_subgroups=true)

  https://github.com/megvadulthangya
        → GitHub user or org

Platform APIs used:
  - Forgejo / Gitea  (code.manjaro.org)
  - GitLab           (gitlab.manjaro.org)
  - GitHub           (github.com)

Changelog
---------
0.1.10
  - Utils mpatch-debug harvesting path changed to
    `harvest/<branch>/<utils_name>/mpatch-debug/` (no `utils/`
    segment).  README now renders clickable per-branch links.
    Set HARVEST_MPATCH_VERBOSE=1 in the environment to see each
    discovered/harvested file on stderr.

0.1.9
  - New: `mpatch` / `mpatch-git` detection.  When either is installed
    (both provide the same `mpatch` binary in $PATH), it is logged during
    the build phase, and after any utils package build failure the
    presence of `src/mpatch-debug/` is checked and reported.  The actual
    harvesting of the `<patch>.patch.report.md` / `<patch>.patch.stdout`
    artifacts is done by harvest-nvidia-logs ≥ 0.7.0.  Official Manjaro
    builds use plain `patch`, so mpatch detection is a no-op there and
    no behaviour changes.

0.1.8
  - LEGACY_KERNEL_DIR_PATTERN now matches non-numeric kernel prefixes
    such as `linux-next` (and any `linux-<word>` form, including
    `linux-rt`, `linux-lts`, `linux-ck`, …).  This lets the builder
    recognise and build out-of-tree kernel modules against the
    custom `linux-next` kernel available from the extra repository.

0.1.7
  - phase_publish now creates a fresh orphan branch and force-pushes it.
    The results branch always contains exactly one commit; no history
    grows across runs.  All cross-run state (history/, driver-changelog.md)
    is preserved as FILES in the working tree, so --diff still works.
  - New --raw-logs and --raw-logs-format CLI flags, passed through to
    harvest-nvidia-logs.  Defaults: 'non-clean' and 'auto'.

Dependencies: Python 3.11+ (for tomllib), git.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Iterable
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


__version__ = "0.1.10"


# ---------------------------------------------------------------------------
# Default paths and constants
# ---------------------------------------------------------------------------

DEFAULT_WORKDIR = Path("/build")
DEFAULT_SOURCES_SUBDIR = "sources"
DEFAULT_HARVEST_SUBDIR = "harvest"

DEFAULT_MANJARO_BRANCH = "testing"
DEFAULT_HISTORY_KEEP = 30

DEFAULT_SOURCE_URL = "https://code.manjaro.org/packages/PKGBUILDs.git"
DEFAULT_RESULTS_BRANCH = "results"

DEFAULT_RAW_LOGS = "all"
DEFAULT_RAW_LOGS_FORMAT = "auto"

HARVEST_BINARY = "harvest-nvidia-logs"

SOURCE_EXCLUDE_PATTERNS = [
    r"-settings$",
    r"driver-assistant",
    r"graphics-drivers",
    r"^lib32-",
    r"bumblebee",
    r"harvest-nvidia-logs",
]

SOURCE_INCLUDE_PATTERNS = [
    re.compile(r"^nvidia$"),
    re.compile(r"^nvidia-open$"),
    re.compile(r"^nvidia-utils$"),
    re.compile(r"^nvidia-\d+xx$"),
    re.compile(r"^nvidia-\d+xx-utils$"),
    re.compile(r"^nvidia-\d+xx-open$"),
]

# Matches both the classic numeric kernel prefixes (linux61, linux66, …)
# and the non-numeric ones like `linux-next`, `linux-rt`, `linux-lts`,
# `linux-ck`, etc.
LEGACY_KERNEL_DIR_PATTERN = re.compile(
    r"^(linux(?:[0-9]+|-[a-zA-Z][a-zA-Z0-9]*))(-rt)?-nvidia-(.+)$"
)

DEBIAN_BASED_SUFFIX = "-debian-based"
NVIDIA_UTILS_NAME_PATTERN = re.compile(r"^nvidia(-\d+xx)?-utils(?:-debian-based)?$")
NVIDIA_KERNEL_TOP_NAME_PATTERN = re.compile(r"^nvidia(-\d+xx)?(-open)?$")

_UNEXPANDABLE_CHARS = ("$", "{", "}", "(", ")")


# ---------------------------------------------------------------------------
# Logging helpers
# ---------------------------------------------------------------------------

QUIET = False


def log(msg: str) -> None:
    if not QUIET:
        print(f"[nvidia-ci] {msg}", file=sys.stderr)


def warn(msg: str) -> None:
    print(f"[nvidia-ci][warn] {msg}", file=sys.stderr)


def die(msg: str, code: int = 1) -> None:
    print(f"[nvidia-ci][error] {msg}", file=sys.stderr)
    sys.exit(code)


def run(cmd: list[str], check: bool = True, capture: bool = False) -> subprocess.CompletedProcess:
    log(f"$ {' '.join(str(c) for c in cmd)}")
    if capture:
        return subprocess.run(cmd, check=check, text=True, capture_output=True)
    return subprocess.run(cmd, check=check)


def looks_like_placeholder(token: str) -> bool:
    low = token.lower()
    for marker in ("xxx", "your_token", "example", "changeme", "placeholder"):
        if marker in low:
            return True
    if len(token) < 20:
        return True
    return False


def _valid_pkgname(name: str) -> bool:
    if not name:
        return False
    for ch in _UNEXPANDABLE_CHARS:
        if ch in name:
            return False
    return True

def _strip_debian_based_suffix(name: str) -> str:
    """Return the base package name for legacy and Debian-based variants."""
    if name.endswith(DEBIAN_BASED_SUFFIX):
        return name[:-len(DEBIAN_BASED_SUFFIX)]
    return name

def _is_dkms_package(name: str) -> bool:
    """Recognize DKMS names with or without the Debian-based suffix."""
    return _strip_debian_based_suffix(name).endswith("-dkms")


# ---------------------------------------------------------------------------
# mpatch helpers
# ---------------------------------------------------------------------------

def _mpatch_available() -> bool:
    """True if the `mpatch` binary is on PATH (mpatch or mpatch-git)."""
    return shutil.which("mpatch") is not None


def _log_mpatch_debug(source_dir: Path, utils_name: str) -> None:
    """
    After a utils build failure, inspect the source tree for mpatch's
    dry-run retry artifacts and log what was found.  The actual harvesting
    of these files is done later by harvest-nvidia-logs ≥ 0.7.0.
    """
    mpatch_debug = source_dir / "src" / "mpatch-debug"
    if not mpatch_debug.is_dir():
        warn(f"  {utils_name}: mpatch installed but no src/mpatch-debug/ — "
             f"build likely failed outside patch application")
        return
    reports = sorted(mpatch_debug.glob("*.patch.report.md"))
    stdouts = sorted(mpatch_debug.glob("*.patch.stdout"))
    if not reports and not stdouts:
        warn(f"  {utils_name}: src/mpatch-debug/ exists but is empty")
        return
    log(f"  {utils_name}: mpatch-debug artifacts: "
        f"{len(reports)} report(s), {len(stdouts)} stdout(s) "
        f"in {mpatch_debug}")


# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------

@dataclass
class SourceRepo:
    url: str
    branch: str
    target: Path
    kind: str
    label: str = ""


@dataclass
class PackageInfo:
    name: str
    pkgver: str
    pkgrel: str
    source_dir: Path
    pkgbuild_path: Path
    dkms_names: list[str]
    kind: str
    branch_label: str = ""
    kernel_prefix: str = ""
    variant: str = ""
    makedepends: list[str] = field(default_factory=list)
    depends: list[str] = field(default_factory=list)
    conflicts: list[str] = field(default_factory=list)
    provides: list[str] = field(default_factory=list)
    required_dkms: str = ""


@dataclass
class UtilsPlan:
    utils: PackageInfo
    closed_dkms: str | None
    open_dkms: str | None
    closed_modules: list[PackageInfo] = field(default_factory=list)
    open_modules: list[PackageInfo] = field(default_factory=list)
    clean_label: str = ""


@dataclass
class BuildPlan:
    utils_plans: list[UtilsPlan] = field(default_factory=list)
    kernels: list[str] = field(default_factory=list)
    available_kernels: set[str] = field(default_factory=set)
    eol_packages: list[dict] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

@dataclass
class Config:
    url: str = DEFAULT_SOURCE_URL
    workdir: Path = DEFAULT_WORKDIR
    source_branch: str | None = None
    drivers_branch: str | None = None
    kernels_branch: str | None = None
    drivers: list[str] = field(default_factory=list)
    exclude_drivers: list[str] = field(default_factory=list)
    kernels: list[str] = field(default_factory=list)
    exclude_kernels: list[str] = field(default_factory=list)
    manjaro_branch: str = DEFAULT_MANJARO_BRANCH
    publish: bool = False
    results_branch: str = DEFAULT_RESULTS_BRANCH
    history_keep: int = DEFAULT_HISTORY_KEEP
    header_lines: int = 10
    raw_logs: str = DEFAULT_RAW_LOGS
    raw_logs_format: str = DEFAULT_RAW_LOGS_FORMAT
    quiet: bool = False

    @property
    def sources_dir(self) -> Path:
        return self.workdir / DEFAULT_SOURCES_SUBDIR

    @property
    def harvest_dir(self) -> Path:
        return self.workdir / DEFAULT_HARVEST_SUBDIR


def load_config(path: Path | None) -> dict:
    if path is None:
        return {}
    if not path.is_file():
        die(f"config file not found: {path}")
    with path.open("rb") as f:
        return tomllib.load(f)


def merge_config(args: argparse.Namespace, toml: dict) -> Config:
    cfg = Config()

    src = toml.get("source", {})
    if "url" in src:
        cfg.url = src["url"]

    branches = toml.get("branches", {})
    cfg.source_branch = branches.get("source")
    cfg.drivers_branch = branches.get("drivers")
    cfg.kernels_branch = branches.get("kernels")

    filt = toml.get("filters", {})
    cfg.drivers = list(filt.get("drivers", []))
    cfg.exclude_drivers = list(filt.get("exclude_drivers", []))
    cfg.kernels = list(filt.get("kernels", []))
    cfg.exclude_kernels = list(filt.get("exclude_kernels", []))

    manj = toml.get("manjaro", {})
    if "branch" in manj:
        cfg.manjaro_branch = manj["branch"]

    raw = toml.get("raw_logs", {})
    if "mode" in raw:
        cfg.raw_logs = raw["mode"]
    if "format" in raw:
        cfg.raw_logs_format = raw["format"]

    harvest = toml.get("harvest", {})
    if "history_keep" in harvest:
        cfg.history_keep = int(harvest["history_keep"])
    if "header_lines" in harvest:
        cfg.header_lines = int(harvest["header_lines"])

    pub = toml.get("publish", {})
    if "enabled" in pub:
        cfg.publish = bool(pub["enabled"])
    if "results_branch" in pub:
        cfg.results_branch = pub["results_branch"]

    if args.url:
        cfg.url = args.url
    if args.workdir:
        cfg.workdir = Path(args.workdir).expanduser().resolve()
    if args.source_branch:
        cfg.source_branch = args.source_branch
    if args.drivers_branch:
        cfg.drivers_branch = args.drivers_branch
    if args.kernels_branch:
        cfg.kernels_branch = args.kernels_branch
    if args.drivers:
        cfg.drivers = [d.strip() for d in args.drivers.split(",") if d.strip()]
    if args.exclude_drivers:
        cfg.exclude_drivers = [
            d.strip() for d in args.exclude_drivers.split(",") if d.strip()
        ]
    if args.kernels:
        cfg.kernels = [k.strip() for k in args.kernels.split(",") if k.strip()]
    if args.exclude_kernels:
        cfg.exclude_kernels = [
            k.strip() for k in args.exclude_kernels.split(",") if k.strip()
        ]
    if args.manjaro_branch:
        cfg.manjaro_branch = args.manjaro_branch
    if args.raw_logs:
        cfg.raw_logs = args.raw_logs
    if args.raw_logs_format:
        cfg.raw_logs_format = args.raw_logs_format
    if args.publish:
        cfg.publish = True
    if args.results_branch:
        cfg.results_branch = args.results_branch
    if args.history_keep is not None:
        cfg.history_keep = args.history_keep
    if args.header_lines is not None:
        cfg.header_lines = args.header_lines
    if args.quiet:
        cfg.quiet = True

    return cfg


# ---------------------------------------------------------------------------
# HTTP helpers
# ---------------------------------------------------------------------------

def http_json(url: str, token: str | None = None) -> object:
    headers = {"User-Agent": f"nvidia-ci/{__version__}"}
    use_token = token and not looks_like_placeholder(token)
    if use_token:
        headers["Authorization"] = f"Bearer {token}"

    req = Request(url, headers=headers)
    try:
        with urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except HTTPError as e:
        if e.code == 401 and use_token:
            warn(f"HTTP 401 with token; retrying without auth for {url}")
            return http_json(url, None)
        die(f"HTTP {e.code} for {url}: {e.reason}")
    except URLError as e:
        die(f"network error for {url}: {e.reason}")


def paginated_json(base_url: str, token: str | None, page_param: str = "page",
                   limit_param: str = "per_page", limit: int = 100,
                   max_pages: int = 20) -> list:
    results: list = []
    for page in range(1, max_pages + 1):
        sep = "&" if "?" in base_url else "?"
        url = f"{base_url}{sep}{limit_param}={limit}&{page_param}={page}"
        data = http_json(url, token)
        if not isinstance(data, list):
            break
        if not data:
            break
        results.extend(data)
        if len(data) < limit:
            break
    return results


def paginated_forgejo_search(base_url: str, token: str | None,
                             limit: int = 50, max_pages: int = 20) -> list:
    results: list = []
    for page in range(1, max_pages + 1):
        sep = "&" if "?" in base_url else "?"
        url = f"{base_url}{sep}limit={limit}&page={page}"
        data = http_json(url, token)
        items: list = []
        if isinstance(data, dict):
            items = data.get("data", []) or []
        elif isinstance(data, list):
            items = data
        if not items:
            break
        results.extend(items)
        if len(items) < limit:
            break
    return results


# ---------------------------------------------------------------------------
# Platform detection
# ---------------------------------------------------------------------------

def detect_platform(url: str) -> str:
    low = url.lower()
    if "github.com" in low or "api.github.com" in low:
        return "github"
    if "gitlab" in low:
        return "gitlab"
    if "code.manjaro.org" in low or "gitea" in low or "forgejo" in low:
        return "forgejo"
    return "unknown"


def is_repo_url(url: str) -> bool:
    return url.lower().rstrip("/").endswith(".git")


def parse_host_path(url: str) -> tuple[str, str | None]:
    url = url.rstrip("/")
    m = re.match(r"^https?://([^/]+)(?:/(.+))?$", url)
    if not m:
        die(f"cannot parse URL: {url}")
    return m.group(1), m.group(2)


# ---------------------------------------------------------------------------
# Phase 1 — discover
# ---------------------------------------------------------------------------

def discover_flat_repo(url: str, cfg: Config) -> list[SourceRepo]:
    branch = cfg.source_branch or "HEAD"
    name = url.rstrip("/").split("/")[-1]
    if name.endswith(".git"):
        name = name[:-4]
    target = cfg.sources_dir / name
    return [SourceRepo(
        url=url,
        branch=branch,
        target=target,
        kind="flat",
        label=name,
    )]


def _filter_and_label(repos: list[dict], cfg: Config) -> list[SourceRepo]:
    selected: list[dict] = []
    for r in repos:
        name = r.get("_name", "")
        if not name:
            continue
        if not any(p.match(name) for p in SOURCE_INCLUDE_PATTERNS):
            continue
        if any(re.search(x, name) for x in SOURCE_EXCLUDE_PATTERNS):
            continue
        selected.append(r)

    out: list[SourceRepo] = []
    for r in selected:
        name = r["_name"]
        kind = "unknown"
        branch = cfg.drivers_branch or r["_default_branch"]
        if name.endswith("-utils"):
            kind = "utils"
        elif name.endswith("-open") or name == "nvidia" or \
                re.match(r"^nvidia-\d+xx$", name):
            kind = "kernel"
            branch = cfg.kernels_branch or r["_default_branch"]

        dir_name = name.rsplit("/", 1)[-1]

        out.append(SourceRepo(
            url=r["_clone_url"],
            branch=branch,
            target=cfg.sources_dir / dir_name,
            kind=kind,
            label=name,
        ))
    return out


def discover_non_flat(url: str, cfg: Config, token: str | None) -> list[SourceRepo]:
    platform = detect_platform(url)
    host, path = parse_host_path(url)
    log(f"discover: platform={platform} host={host} path={path or '(none)'}")

    repos: list[dict] = []

    if platform == "github":
        if path is None:
            die("GitHub requires a user or org in the URL "
                "(e.g. https://github.com/megvadulthangya)")
        tried = []
        for api_tpl in (f"https://api.github.com/users/{path}/repos",
                        f"https://api.github.com/orgs/{path}/repos"):
            tried.append(api_tpl)
            try:
                result = paginated_json(api_tpl, token)
            except SystemExit:
                continue
            if result:
                repos = result
                break
        if not repos:
            die(f"GitHub: no repos found for '{path}' (tried {', '.join(tried)})")
        for r in repos:
            r["_clone_url"] = r["clone_url"]
            r["_default_branch"] = r.get("default_branch", "main")
            r["_name"] = r["name"]

    elif platform == "gitlab":
        if path is None:
            api = f"https://{host}/api/v4/projects?search=nvidia"
            repos = paginated_json(api, token)
        else:
            encoded = quote(path, safe="")
            api = (f"https://{host}/api/v4/groups/{encoded}/projects"
                   f"?include_subgroups=true")
            repos = paginated_json(api, token)
        for r in repos:
            r["_clone_url"] = r["http_url_to_repo"]
            r["_default_branch"] = r.get("default_branch") or "main"
            r["_name"] = r["path"]

    elif platform == "forgejo":
        if path is None:
            api = f"https://{host}/api/v1/repos/search?q=nvidia"
            repos = paginated_forgejo_search(api, token)
        else:
            api = f"https://{host}/api/v1/orgs/{path}/repos"
            repos = paginated_json(api, token,
                                   page_param="page", limit_param="limit",
                                   limit=50)
        for r in repos:
            r["_clone_url"] = r.get("clone_url", "")
            r["_default_branch"] = r.get("default_branch") or "main"
            r["_name"] = r.get("name", "")

    else:
        die(f"unsupported URL for non-flat discovery: {url}")

    log(f"discover: api returned {len(repos)} repo(s)")

    out = _filter_and_label(repos, cfg)
    log(f"discover: after filtering: {len(out)} source(s)")
    return out


def phase_discover(cfg: Config, token: str | None) -> list[SourceRepo]:
    cfg.sources_dir.mkdir(parents=True, exist_ok=True)

    if is_repo_url(cfg.url):
        sources = discover_flat_repo(cfg.url, cfg)
    else:
        sources = discover_non_flat(cfg.url, cfg, token)

    manifest = cfg.sources_dir / "sources.json"
    manifest.write_text(json.dumps([asdict(s) for s in sources],
                                   indent=2, default=str))

    log(f"discover: {len(sources)} source(s) -> {manifest}")
    return sources


# ---------------------------------------------------------------------------
# Phase 2 — clone
# ---------------------------------------------------------------------------

def phase_clone(cfg: Config) -> None:
    manifest = cfg.sources_dir / "sources.json"
    if not manifest.is_file():
        die("no sources manifest — run discover first")
    data = json.loads(manifest.read_text())
    sources = [SourceRepo(
        url=d["url"],
        branch=d["branch"],
        target=Path(d["target"]),
        kind=d["kind"],
        label=d.get("label", ""),
    ) for d in data]

    for s in sources:
        if s.target.is_dir() and (s.target / ".git").is_dir():
            log(f"already cloned: {s.target}")
            continue
        s.target.parent.mkdir(parents=True, exist_ok=True)
        cmd = ["git", "clone", "--depth=1"]
        if s.branch and s.branch != "HEAD":
            cmd += ["--branch", s.branch]
        cmd += [s.url, str(s.target)]
        try:
            run(cmd)
        except subprocess.CalledProcessError as e:
            warn(f"clone failed for {s.url} @ {s.branch}: {e}")
            continue
    log("clone: done")


# ---------------------------------------------------------------------------
# PKGBUILD parsing
# ---------------------------------------------------------------------------

_RE_ASSIGN = re.compile(
    r"^\s*(pkgname|pkgbase|pkgver|pkgrel|depends|makedepends|conflicts|provides)\s*=\s*(.+)$"
)

_RE_ARRAY_ITEM = re.compile(r"'([^']*)'|\"([^\"]*)\"|(\S+)")


def _parse_array_literal(raw: str) -> list[str]:
    items: list[str] = []
    for m in _RE_ARRAY_ITEM.finditer(raw):
        val = m.group(1) or m.group(2) or m.group(3) or ""
        val = val.strip().rstrip(",")
        if not val:
            continue
        if val.startswith("$") or val.startswith("(") or val.endswith(")"):
            continue
        items.append(val)
    return items


def _extract_array(text: str, varname: str) -> str:
    pattern = re.compile(rf"^\s*{varname}\s*=\s*\(", re.MULTILINE)
    m = pattern.search(text)
    if not m:
        return ""
    start = m.end() - 1
    depth = 0
    i = start
    in_single = False
    in_double = False
    while i < len(text):
        c = text[i]
        if c == "'" and not in_double:
            in_single = not in_single
        elif c == '"' and not in_single:
            in_double = not in_double
        elif not in_single and not in_double:
            if c == "(":
                depth += 1
            elif c == ")":
                depth -= 1
                if depth == 0:
                    return text[start + 1:i]
        i += 1
    return ""


def parse_pkgbuild(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    normalized = re.sub(r"\\\n", " ", text)

    result: dict = {
        "pkgbase": None,
        "pkgname": [],
        "pkgver": None,
        "pkgrel": None,
        "depends": [],
        "makedepends": [],
        "conflicts": [],
        "provides": [],
    }

    for line in normalized.splitlines():
        m = _RE_ASSIGN.match(line)
        if not m:
            continue
        key, raw = m.group(1), m.group(2).strip()

        if key == "pkgbase":
            result["pkgbase"] = raw.strip("'\"")
        elif key == "pkgver":
            result["pkgver"] = raw.strip("'\"")
        elif key == "pkgrel":
            result["pkgrel"] = raw.strip("'\"")
        elif key == "pkgname":
            if raw.startswith("("):
                result["pkgname"] = _parse_array_literal(_extract_array(text, "pkgname"))
            else:
                result["pkgname"] = [raw.strip("'\"")]
        elif key in ("depends", "makedepends", "conflicts", "provides"):
            if raw.startswith("("):
                result[key] = _parse_array_literal(_extract_array(text, key))
            else:
                result[key] = [raw.strip("'\"")]

    return result


# ---------------------------------------------------------------------------
# Phase 3 — inspect
# ---------------------------------------------------------------------------

def _branch_label_from_utils_name(name: str) -> str:
    name = _strip_debian_based_suffix(name)
    if name == "nvidia-utils":
        return "current"
    m = re.match(r"^nvidia-(\d+xx)-utils$", name)
    if m:
        return m.group(1)
    return name


def _branch_label_from_kernel_dir(name: str, prefix: str) -> str:
    if name in ("nvidia", "nvidia-open"):
        return name
    m = re.match(r"^nvidia-(\d+xx)(-open)?$", name)
    if m:
        return m.group(1) + (m.group(2) or "")
    return name


def _normalize_branch_label(label: str) -> str:
    if label.endswith("-open"):
        return label[:-len("-open")]
    if label == "nvidia-open":
        return "nvidia"
    return label


def _kernel_prefix_variant(prefix_dir_name: str) -> tuple[str, str]:
    base = prefix_dir_name[: -len("-extramodules")]
    variant = "rt" if base.endswith("-rt") else "normal"
    return base, variant


def _is_nvidia_related(parent: Path, top_name: str) -> bool:
    if top_name.startswith("nvidia"):
        return True
    if "nvidia" in str(parent).lower():
        return True
    return False


def _parse_all_pkgbuilds(cfg: Config) -> list[PackageInfo]:
    out: list[PackageInfo] = []
    root = cfg.sources_dir

    for pkgbuild in sorted(root.rglob("PKGBUILD")):
        parent = pkgbuild.parent
        if ".git" in parent.parts:
            continue
        try:
            meta = parse_pkgbuild(pkgbuild)
        except Exception as e:
            warn(f"failed to parse {pkgbuild}: {e}")
            continue

        pkgname_list: list[str] = meta.get("pkgname") or []
        pkgbase: str | None = meta.get("pkgbase")
        top_name = pkgbase or (pkgname_list[0] if pkgname_list else parent.name)

        if not _is_nvidia_related(parent, top_name):
            continue

        dkms_names = [n for n in pkgname_list if _is_dkms_package(n)]

        kind = "unknown"
        branch_label = ""
        kernel_prefix = ""
        variant = ""

        m_legacy = LEGACY_KERNEL_DIR_PATTERN.match(parent.name)
        if m_legacy:
            kernel_prefix = m_legacy.group(1) + (m_legacy.group(2) or "")
            variant = "rt" if m_legacy.group(2) else "normal"
            branch_label = m_legacy.group(3)
            kind = "kernel"

        if kind == "unknown":
            extramod_idx = None
            for i, p in enumerate(parent.parts):
                if p.endswith("-extramodules"):
                    extramod_idx = i
                    break
            if extramod_idx is not None and extramod_idx + 1 < len(parent.parts):
                kernel_prefix, variant = _kernel_prefix_variant(parent.parts[extramod_idx])
                nv_dir = parent.parts[extramod_idx + 1]
                branch_label = _branch_label_from_kernel_dir(nv_dir, kernel_prefix)
                kind = "kernel"

        if kind == "unknown" and NVIDIA_UTILS_NAME_PATTERN.match(top_name):
            branch_label = _branch_label_from_utils_name(top_name)
            kind = "utils"

        if kind == "unknown" and NVIDIA_KERNEL_TOP_NAME_PATTERN.match(top_name):
            branch_label = _branch_label_from_kernel_dir(top_name, "")
            kind = "kernel"

        if kind == "unknown":
            continue

        required_dkms = ""
        for dep in meta.get("makedepends", []) + meta.get("depends", []):
            base = dep.split("=", 1)[0].split(">", 1)[0].split("<", 1)[0].strip()
            if _is_dkms_package(base):
                required_dkms = base
                break

        out.append(PackageInfo(
            name=top_name,
            pkgver=meta.get("pkgver", "0"),
            pkgrel=meta.get("pkgrel", "1"),
            source_dir=parent,
            pkgbuild_path=pkgbuild,
            dkms_names=dkms_names,
            kind=kind,
            branch_label=branch_label,
            kernel_prefix=kernel_prefix,
            variant=variant,
            makedepends=meta.get("makedepends", []),
            depends=meta.get("depends", []),
            conflicts=meta.get("conflicts", []),
            provides=meta.get("provides", []),
            required_dkms=required_dkms,
        ))

    return out


def _apply_filters(pkgs: list[PackageInfo], cfg: Config) -> list[PackageInfo]:
    out = pkgs
    if cfg.drivers:
        # Open and closed kernel packages belong to the same driver family.
        # Normalize both the requested labels and package labels before
        # filtering so a family selection retains its open kernel variants.
        wanted = {_normalize_branch_label(label.strip()) for label in cfg.drivers}
        out = [
            p for p in out
            if _normalize_branch_label(p.branch_label) in wanted
        ]
    if cfg.exclude_drivers:
        skip = {_normalize_branch_label(label.strip()) for label in cfg.exclude_drivers}
        out = [
            p for p in out
            if _normalize_branch_label(p.branch_label) not in skip
        ]
    if cfg.kernels:
        wanted = set(cfg.kernels)
        out = [p for p in out
               if p.kind != "kernel" or p.kernel_prefix in wanted]
    if cfg.exclude_kernels:
        skip = set(cfg.exclude_kernels)
        out = [p for p in out
               if p.kind != "kernel" or p.kernel_prefix not in skip]
    return out


def _build_plan(pkgs: list[PackageInfo]) -> BuildPlan:
    plan = BuildPlan()

    kernels: set[str] = set()
    for p in pkgs:
        if p.kind == "kernel" and p.kernel_prefix:
            kernels.add(p.kernel_prefix)
    plan.kernels = sorted(kernels)

    utils_pkgs = [p for p in pkgs if p.kind == "utils"]
    kernel_pkgs = [p for p in pkgs if p.kind == "kernel"]

    for u in sorted(utils_pkgs, key=lambda x: x.branch_label):
        closed = None
        open_dkms = None
        for d in u.dkms_names:
            normalized_dkms = _strip_debian_based_suffix(d)
            if normalized_dkms.endswith("-open-dkms"):
                open_dkms = d
            elif _is_dkms_package(d):
                closed = d

        closed_modules: list[PackageInfo] = []
        open_modules: list[PackageInfo] = []

        u_label_norm = _normalize_branch_label(u.branch_label)

        for k in kernel_pkgs:
            k_label_norm = _normalize_branch_label(k.branch_label)
            if k_label_norm != u_label_norm:
                if not (u_label_norm == "current" and k_label_norm == "nvidia"):
                    continue

            is_open = False
            if open_dkms and (
                _strip_debian_based_suffix(k.required_dkms)
                == _strip_debian_based_suffix(open_dkms)
            ):
                is_open = True
            elif "-open" in k.branch_label:
                is_open = True
            elif k.source_dir.name.endswith("-open"):
                is_open = True

            if is_open:
                open_modules.append(k)
            else:
                closed_modules.append(k)

        plan.utils_plans.append(UtilsPlan(
            utils=u,
            closed_dkms=closed,
            open_dkms=open_dkms,
            closed_modules=sorted(closed_modules,
                                  key=lambda x: (x.kernel_prefix, x.variant)),
            open_modules=sorted(open_modules,
                                key=lambda x: (x.kernel_prefix, x.variant)),
            clean_label=u.branch_label,
        ))

    return plan


def phase_inspect(cfg: Config) -> BuildPlan:
    log("inspect: parsing PKGBUILDs...")
    all_pkgs = _parse_all_pkgbuilds(cfg)
    log(f"inspect: found {len(all_pkgs)} nvidia PKGBUILD(s)")

    kinds: dict[str, int] = {}
    for p in all_pkgs:
        kinds[p.kind] = kinds.get(p.kind, 0) + 1
    log("inspect: kinds = " + ", ".join(
        f"{k}={v}" for k, v in sorted(kinds.items())))

    filtered = _apply_filters(all_pkgs, cfg)
    log(f"inspect: {len(filtered)} after filter")

    plan = _build_plan(filtered)
    log(f"inspect: {len(plan.utils_plans)} utils plan(s), "
        f"kernels: {', '.join(plan.kernels) or '—'}")

    for up in plan.utils_plans:
        kind = "complex" if up.open_dkms else "simple"
        log(f"  {up.utils.name} [{kind}] "
            f"closed_modules={len(up.closed_modules)} "
            f"open_modules={len(up.open_modules)}")

    plan_path = cfg.workdir / "build-plan.json"
    plan_path.write_text(json.dumps({
        "kernels": plan.kernels,
        "utils_plans": [
            {
                "utils_name": up.utils.name,
                "utils_dir": str(up.utils.source_dir),
                "utils_pkgver": up.utils.pkgver,
                "utils_pkgrel": up.utils.pkgrel,
                "closed_dkms": up.closed_dkms,
                "open_dkms": up.open_dkms,
                "clean_label": up.clean_label,
                "closed_modules": [
                    {
                        "name": m.name,
                        "dir": str(m.source_dir),
                        "kernel_prefix": m.kernel_prefix,
                        "variant": m.variant,
                        "required_dkms": m.required_dkms,
                    }
                    for m in up.closed_modules
                ],
                "open_modules": [
                    {
                        "name": m.name,
                        "dir": str(m.source_dir),
                        "kernel_prefix": m.kernel_prefix,
                        "variant": m.variant,
                        "required_dkms": m.required_dkms,
                    }
                    for m in up.open_modules
                ],
            }
            for up in plan.utils_plans
        ],
    }, indent=2, default=str))

    log(f"inspect: plan written to {plan_path}")
    return plan


# ---------------------------------------------------------------------------
# Phase 4 — EOL check
# ---------------------------------------------------------------------------

def _pacman_query(name: str) -> tuple[str, str] | None:
    try:
        proc = subprocess.run(
            ["pacman", "-Si", name],
            text=True, capture_output=True, check=False,
        )
    except FileNotFoundError:
        return None
    if proc.returncode != 0:
        return None
    version = ""
    repo = ""
    for line in proc.stdout.splitlines():
        if line.startswith("Repository"):
            repo = line.split(":", 1)[1].strip()
        elif line.startswith("Version"):
            version = line.split(":", 1)[1].strip()
    if version:
        return version, repo
    return None


def phase_eol(cfg: Config, plan: BuildPlan) -> list[dict]:
    log("eol: querying pacman for each package...")
    results: list[dict] = []
    seen: set[str] = set()

    for up in plan.utils_plans:
        candidates: list[str] = [up.utils.name]
        candidates.extend(up.utils.dkms_names)
        for m in up.closed_modules + up.open_modules:
            candidates.append(m.name)

        for name in candidates:
            if not _valid_pkgname(name):
                continue
            if name in seen:
                continue
            seen.add(name)
            hit = _pacman_query(name)
            if hit is None:
                results.append({
                    "package": name,
                    "repo_version": None,
                    "manjaro_version": None,
                    "status": "not-in-manjaro",
                })
            else:
                manjaro_ver, repo = hit
                results.append({
                    "package": name,
                    "repo_version": None,
                    "manjaro_version": manjaro_ver,
                    "repo_name": repo,
                    "status": "ok",
                })

    for up in plan.utils_plans:
        expected = f"{up.utils.pkgver}-{up.utils.pkgrel}"
        if not _valid_pkgname(up.utils.name):
            continue
        for r in results:
            if r["package"] == up.utils.name:
                r["repo_version"] = expected
                if r["manjaro_version"] and \
                        not r["manjaro_version"].startswith(up.utils.pkgver):
                    r["status"] = "stale"

    for prefix in plan.kernels:
        hit = _pacman_query(prefix)
        results.append({
            "package": prefix,
            "repo_version": None,
            "manjaro_version": hit[0] if hit else None,
            "status": "ok" if hit else "not-in-manjaro",
        })
        if hit is not None:
            plan.available_kernels.add(prefix)

    eol_path = cfg.workdir / "eol-list.json"
    eol_path.write_text(json.dumps(results, indent=2))

    n_bad = sum(1 for r in results if r["status"] != "ok")
    log(f"eol: {n_bad}/{len(results)} package(s) flagged -> {eol_path}")
    log(f"eol: available kernels: "
        f"{', '.join(sorted(plan.available_kernels)) or '—'}")
    return results


# ---------------------------------------------------------------------------
# Phase 5 — build
# ---------------------------------------------------------------------------

def _makepkg(dir_: Path, install: bool) -> bool:
    args = ["makepkg"]
    args.append("-si" if install else "-s")
    args += ["--noconfirm", "--skippgpcheck"]
    try:
        subprocess.run(args, cwd=dir_, check=True)
        return True
    except subprocess.CalledProcessError as e:
        warn(f"makepkg failed in {dir_}: exit {e.returncode}")
        return False


def _pacman_install(files: Iterable[Path]) -> bool:
    files = [f for f in files if f.is_file()]
    if not files:
        return False
    try:
        subprocess.run(
            ["sudo", "pacman", "-U", "--noconfirm"] + [str(f) for f in files],
            check=True,
        )
        return True
    except subprocess.CalledProcessError as e:
        warn(f"pacman -U failed: exit {e.returncode}")
        return False


def _cleanup(cfg: Config, label: str) -> None:
    script = cfg.workdir / "clean-nvidia-container.sh"
    if not script.is_file():
        alt = Path(__file__).parent / "clean-nvidia-container.sh"
        if alt.is_file():
            script = alt
    if not script.is_file():
        warn(f"cleanup script not found, skipping ({label})")
        return
    try:
        subprocess.run(["sudo", "bash", str(script), label], check=False)
    except FileNotFoundError:
        warn("sudo not available; cleanup skipped")


def _glob_artifacts(dir_: Path, patterns: list[str]) -> list[Path]:
    out: list[Path] = []
    for pat in patterns:
        out.extend(sorted(dir_.glob(pat)))
    return out

def _utils_artifact_patterns(
    utils_name: str, closed_dkms: str | None
) -> list[str]:
    """Return split-package artifact patterns for either naming scheme."""
    flavor_suffix = ""
    base_name = utils_name
    if base_name.endswith(DEBIAN_BASED_SUFFIX):
        base_name = base_name[:-len(DEBIAN_BASED_SUFFIX)]
        flavor_suffix = DEBIAN_BASED_SUFFIX

    if not base_name.endswith("-utils"):
        raise ValueError(
            f"Not a recognized NVIDIA utils package name: {utils_name!r}"
        )

    stem = base_name[:-len("-utils")]
    patterns = [
        f"{utils_name}-*.pkg.tar.zst",
        f"opencl-{stem}{flavor_suffix}-*.pkg.tar.zst",
        f"mhwd-{stem}{flavor_suffix}-*.pkg.tar.zst",
    ]
    if closed_dkms:
        patterns.append(f"{closed_dkms}-*.pkg.tar.zst")
    return patterns

def phase_build(cfg: Config, plan: BuildPlan) -> None:
    if not plan.available_kernels and plan.kernels:
        for prefix in plan.kernels:
            if _pacman_query(prefix) is not None:
                plan.available_kernels.add(prefix)
        log(f"build: available kernels (from pacman): "
            f"{', '.join(sorted(plan.available_kernels)) or '—'}")

    skipped_kernels = sorted(set(plan.kernels) - plan.available_kernels)
    if skipped_kernels:
        warn(f"build: skipping kernels not in Manjaro repo: "
             f"{', '.join(skipped_kernels)}")

    mpatch_ok = _mpatch_available()
    if mpatch_ok:
        log("build: mpatch detected — failed utils builds will produce "
            "mpatch-debug artifacts")
    else:
        log("build: mpatch not installed — utils use plain patch, "
            "no mpatch-debug artifacts")

    def build_modules(modules: list[PackageInfo]) -> None:
        for m in modules:
            if m.kernel_prefix and m.kernel_prefix not in plan.available_kernels:
                log(f"  skip {m.name} — kernel {m.kernel_prefix} not available")
                continue
            _makepkg(m.source_dir, install=False)

    for up in plan.utils_plans:
        log(f"=== build: {up.utils.name} ===")
        is_complex = up.open_dkms is not None

        if not is_complex:
            if not _makepkg(up.utils.source_dir, install=True):
                warn(f"skipping kernel modules for {up.utils.name}")
                if mpatch_ok:
                    _log_mpatch_debug(up.utils.source_dir, up.utils.name)
                _cleanup(cfg, up.clean_label)
                continue
            build_modules(up.closed_modules)
            _cleanup(cfg, up.clean_label)
            continue

        if not _makepkg(up.utils.source_dir, install=False):
            warn(f"skipping kernel modules for {up.utils.name}")
            if mpatch_ok:
                _log_mpatch_debug(up.utils.source_dir, up.utils.name)
            _cleanup(cfg, up.clean_label)
            continue

        closed_files = _glob_artifacts(
            up.utils.source_dir,
            _utils_artifact_patterns(up.utils.name, up.closed_dkms),
        )
        _pacman_install(closed_files)

        build_modules(up.closed_modules)

        _cleanup(cfg, up.clean_label)

        userspace_files = _glob_artifacts(up.utils.source_dir, [
            f"{up.utils.name}-*.pkg.tar.zst",
        ])
        _pacman_install(userspace_files)

        open_files = _glob_artifacts(up.utils.source_dir, [
            f"{up.open_dkms}-*.pkg.tar.zst",
        ])
        _pacman_install(open_files)

        build_modules(up.open_modules)

        _cleanup(cfg, up.clean_label)

    log("build: done")


# ---------------------------------------------------------------------------
# Phase 6 — harvest
# ---------------------------------------------------------------------------

def phase_harvest(cfg: Config) -> None:
    cfg.harvest_dir.mkdir(parents=True, exist_ok=True)

    binary = shutil.which(HARVEST_BINARY)
    if not binary:
        alt = Path(__file__).parent / HARVEST_BINARY
        if alt.is_file():
            binary = str(alt)
    if not binary:
        die(f"{HARVEST_BINARY} not found in PATH or alongside this script")

    changelog = cfg.harvest_dir / "driver-changelog.md"

    base_args = [
        binary,
        "-d", str(cfg.sources_dir),
        "-o", str(cfg.harvest_dir),
        "--diff",
        "--history-keep", str(cfg.history_keep),
        "-n", str(cfg.header_lines),
        "--raw-logs", cfg.raw_logs,
        "--raw-logs-format", cfg.raw_logs_format,
        "-q",
    ]
    # Optional verbose mpatch diagnostics (env-gated so workflows don't
    # need a new input).
    if os.environ.get("HARVEST_MPATCH_VERBOSE", "") not in ("", "0", "false"):
        base_args.append("--mpatch-verbose")

    full_args = base_args + ["--changelog", str(changelog)]

    proc = subprocess.run(full_args, check=False)
    if proc.returncode != 0:
        warn(f"harvest exit {proc.returncode} with --changelog; retrying "
             f"without it (older harvest-nvidia-logs installed?)")
        proc = subprocess.run(base_args, check=False)
        if proc.returncode != 0:
            die(f"harvest failed with exit {proc.returncode}")

    index = cfg.harvest_dir / "INDEX.md"
    readme = cfg.harvest_dir / "README.md"
    if index.is_file():
        readme.write_text(index.read_text())
        index.unlink()

    for d in sorted((cfg.harvest_dir / "history").glob("*/")):
        idx = d / "INDEX.md"
        rme = d / "README.md"
        if idx.is_file():
            rme.write_text(idx.read_text())
            idx.unlink()

    eol_path = cfg.workdir / "eol-list.json"
    if eol_path.is_file():
        eol_data = json.loads(eol_path.read_text())
        bad = [r for r in eol_data if r["status"] != "ok"]
        if bad:
            lines = ["", "## ⚠ EOL / Out-of-sync packages", ""]
            lines.append("| Package | Repo version | Manjaro version | Status |")
            lines.append("|---------|--------------|-----------------|--------|")
            for r in bad:
                rv = r.get("repo_version") or "—"
                mv = r.get("manjaro_version") or "—"
                lines.append(
                    f"| `{r['package']}` | {rv} | {mv} | {r['status']} |"
                )
            lines.append("")
            readme.write_text(readme.read_text() + "\n".join(lines) + "\n")
            log(f"harvest: appended {len(bad)} EOL row(s) to README.md")

    log(f"harvest: output in {cfg.harvest_dir}")


# ---------------------------------------------------------------------------
# Phase 7 — publish
# ---------------------------------------------------------------------------

def phase_publish(cfg: Config) -> None:
    if not cfg.publish:
        log("publish: disabled (--publish not set)")
        return

    token = os.environ.get("GITHUB_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo:
        die("publish: GITHUB_TOKEN and GITHUB_REPOSITORY must be set")
    if looks_like_placeholder(token):
        die("publish: GITHUB_TOKEN looks like a placeholder")

    remote_url = f"https://x-access-token:{token}@github.com/{repo}.git"
    tmp = Path("/tmp/nvidia-ci-publish")
    if tmp.exists():
        shutil.rmtree(tmp)

    run(["git", "clone", remote_url, str(tmp)])
    subprocess.run(
        ["git", "config", "user.email",
         "github-actions[bot]@users.noreply.github.com"],
        cwd=tmp, check=True,
    )
    subprocess.run(
        ["git", "config", "user.name", "github-actions[bot]"],
        cwd=tmp, check=True,
    )

    # Fresh orphan branch — always exactly one commit, no history bloat.
    # Cross-run state (history/, driver-changelog.md) is preserved as
    # ordinary files in the working tree.
    subprocess.run(
        ["git", "checkout", "--orphan", cfg.results_branch],
        cwd=tmp, check=True,
    )

    # Wipe the working tree but keep .git
    for child in tmp.iterdir():
        if child.name == ".git":
            continue
        if child.is_dir():
            shutil.rmtree(child)
        else:
            child.unlink()

    # Copy the harvest output over
    for child in cfg.harvest_dir.iterdir():
        dst = tmp / child.name
        if child.is_dir():
            shutil.copytree(child, dst)
        else:
            shutil.copy2(child, dst)

    # Defensive: remove any INDEX.md that might have survived
    for idx in tmp.rglob("INDEX.md"):
        idx.unlink()

    subprocess.run(["git", "add", "-A"], cwd=tmp, check=True)
    diff = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=tmp)
    if diff.returncode == 0:
        log("publish: no changes to commit")
        return

    ts = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    subprocess.run(["git", "commit", "-m", f"harvest: {ts}"], cwd=tmp, check=True)
    subprocess.run(
        ["git", "push", "--force", "origin", cfg.results_branch],
        cwd=tmp, check=True,
    )
    log(f"publish: pushed to {cfg.results_branch}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="nvidia-ci",
        description="Build and harvest NVIDIA driver branches across "
                    "multiple Manjaro kernels.",
    )
    p.add_argument("--url", help="Source URL (see module docstring)")
    p.add_argument("--workdir", help=f"Work directory (default: {DEFAULT_WORKDIR})")
    p.add_argument("--config", help="TOML config file")

    p.add_argument("--all", action="store_true",
                   help="Run all phases")
    p.add_argument("--phase", choices=[
        "discover", "clone", "inspect", "eol", "build", "harvest", "publish",
    ], help="Run a single phase")

    p.add_argument("--source-branch",
                   help="Branch override for a flat source repo")
    p.add_argument("--drivers-branch",
                   help="Branch override for utils/driver repos (non-flat)")
    p.add_argument("--kernels-branch",
                   help="Branch override for kernel modules (non-flat)")

    p.add_argument("--drivers", help="Comma-separated driver whitelist")
    p.add_argument("--exclude-drivers", help="Comma-separated driver blacklist")
    p.add_argument("--kernels", help="Comma-separated kernel prefix whitelist")
    p.add_argument("--exclude-kernels", help="Comma-separated kernel prefix blacklist")

    p.add_argument("--manjaro-branch",
                   choices=["stable", "testing", "unstable"],
                   help=f"Manjaro branch (default: {DEFAULT_MANJARO_BRANCH})")

    p.add_argument("--raw-logs",
                   choices=["none", "non-clean", "all"],
                   help=f"Archive raw make.log (default: {DEFAULT_RAW_LOGS})")
    p.add_argument("--raw-logs-format",
                   choices=["auto", "zstd", "gzip", "none"],
                   help=f"Compression for raw logs (default: {DEFAULT_RAW_LOGS_FORMAT})")

    p.add_argument("--publish", action="store_true",
                   help="Push results to the results branch (GitHub Actions only)")
    p.add_argument("--results-branch",
                   help=f"Results branch (default: {DEFAULT_RESULTS_BRANCH})")
    p.add_argument("--history-keep", type=int,
                   help=f"History snapshots to keep (default: {DEFAULT_HISTORY_KEEP})")
    p.add_argument("--header-lines", type=int, help="Header lines per make.log")

    p.add_argument("-q", "--quiet", action="store_true")
    p.add_argument("--version", action="version",
                   version=f"%(prog)s {__version__}")
    return p


def main(argv: list[str] | None = None) -> int:
    global QUIET

    args = build_parser().parse_args(argv)
    toml = load_config(Path(args.config)) if args.config else {}
    cfg = merge_config(args, toml)
    QUIET = cfg.quiet

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GITLAB_TOKEN")

    plan: BuildPlan | None = None

    def get_plan() -> BuildPlan:
        nonlocal plan
        if plan is None:
            plan = phase_inspect(cfg)
        return plan

    if args.phase == "discover":
        phase_discover(cfg, token)
        return 0
    if args.phase == "clone":
        phase_clone(cfg)
        return 0
    if args.phase == "inspect":
        phase_inspect(cfg)
        return 0
    if args.phase == "eol":
        phase_eol(cfg, get_plan())
        return 0
    if args.phase == "build":
        phase_build(cfg, get_plan())
        return 0
    if args.phase == "harvest":
        phase_harvest(cfg)
        return 0
    if args.phase == "publish":
        phase_publish(cfg)
        return 0

    if args.all:
        phase_discover(cfg, token)
        phase_clone(cfg)
        plan = phase_inspect(cfg)
        phase_eol(cfg, plan)
        phase_build(cfg, plan)
        phase_harvest(cfg)
        if cfg.publish:
            phase_publish(cfg)
        return 0

    build_parser().print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())

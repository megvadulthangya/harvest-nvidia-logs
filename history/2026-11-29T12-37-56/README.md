# Harvest Index — 2026-11-29 12:37:56 

## TL;DR

- **State:** ❗2 failed · 🔍0 suspicious · ⚠10 warnings · ✅18 clean · 🚫0 not-built
- **Action needed:** none — no actionable cross-build warnings
- **Informational:** 4 build-system signature(s) — no driver fix needed
- **Since last run (`2026-11-22T11-32-45`):** ✅1 resolved · 🆕0 new · 🔀3 status changes

## 📊 Changes since 2026-11-22T11-32-45

### ✅ Resolved signatures (1)

- `warning: Please avoid flushing system-wide workqueues. [-Wattribute-warning]`

### 🆕 New signatures (0)

_None._

### 🔀 Status changes (3)

- `340xx/normal/linux-next-nvidia-340xx`: ❗ failed → ⚠ warnings
- `340xx/normal/linux74-nvidia-340xx`: ❗ failed → ⚠ warnings
- `390xx/normal/linux-next-nvidia-390xx`: ❗ failed → ✅ clean

### 📉 Changed hit counts (2)

- `warning: ignoring old recipe for target 'Module.symvers'` — 2 → 4 (+2)
- `warning: overriding recipe for target 'Module.symvers'` — 2 → 4 (+2)

### ➕ New builds (10)

- `470xx/normal`: linux-next-nvidia-470xx, linux61-nvidia-470xx, linux612-nvidia-470xx, linux618-nvidia-470xx, linux66-nvidia-470xx, linux73-nvidia-470xx, linux74-nvidia-470xx
- `470xx/rt`: linux61-rt-nvidia-470xx, linux612-rt-nvidia-470xx, linux66-rt-nvidia-470xx


## Overview

- **Diag root:** `/build/sources`
- **Harvest:**   `/build/harvest`
- **Branches:**  340xx, 390xx, 470xx
- **Builds:** 30 — ❗2 failed, 🔍0 suspicious, ⚠10 warn, ✅18 clean, 🚫0 not-built
- **Warning signatures:** 4 total — 0 actionable across multiple builds, 4 informational, 0 unique to one build
- **Suspicious signatures:** 0  ·  **integrity issues:** 0 builds  ·  **integrity notes:** 0 builds

## Legend

| Symbol | Status | Meaning |
|:------:|--------|---------|
| ❗ | failed     | make.log contains real errors — **blocker** |
| 🔍 | suspicious | no errors, but suspicious lines or integrity issues |
| ⚠  | warnings   | built, no errors, non-noise warnings to review |
| ✅ | clean      | built, no errors, only known noise |
| 🚫 | not-built  | no make.log at all |
| 🧪 | utils      | userspace utils failure, mpatch debug archived |

Per-build detail lives in the harvest tree, one directory per kernel: `00-header.txt`, `01-errors.txt`, `02-warnings.txt`, `03-noise.txt`, `04-suspicious.txt`, `summary.txt`.

For non-clean builds (warnings, suspicious, failures), the raw `make.log` is archived in the same directory as `make.log.zst` (or `.gz` / plain).

## Status table

| # | Branch | Variant | Kernel | Driver | Status | Err | Clean (uniq/total) | Susp | Noise | Integ |
|---|--------|---------|--------|--------|:------:|----:|-------------------:|-----:|------:|:-----:|
| 1 | 340xx | normal | 6.1.193-1-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 1 |  |
| 2 | 340xx | normal | 6.12.119-1-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 1 |  |
| 3 | 340xx | normal | 6.18.65-1-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 0 |  |
| 4 | 340xx | normal | 6.6.163-1-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 1 |  |
| 5 | 340xx | normal | 7.3.6-1-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 0 |  |
| 6 | 340xx | normal | 7.4.0-rc4-1-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 0 |  |
| 7 | 340xx | normal | 7.4.0-rc4-next-20261124-1-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 0 |  |
| 8 | 340xx | rt | 6.1.192-1-rt72-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 1 |  |
| 9 | 340xx | rt | 6.12.118-1-rt24-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 1 |  |
| 10 | 340xx | rt | 6.6.162-1-rt84-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 1 |  |
| 11 | 390xx | normal | 6.1.193-1-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 164942 |  |
| 12 | 390xx | normal | 6.12.119-1-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 13 | 390xx | normal | 6.18.65-1-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 14 | 390xx | normal | 6.6.163-1-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 15 | 390xx | normal | 7.3.6-1-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 16 | 390xx | normal | 7.4.0-rc4-1-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 17 | 390xx | normal | 7.4.0-rc4-next-20261124-1-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 18 | 390xx | rt | 6.1.192-1-rt72-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 164942 |  |
| 19 | 390xx | rt | 6.12.118-1-rt24-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 20 | 390xx | rt | 6.6.162-1-rt84-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 21 | 470xx | normal | 6.1.193-1-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 157265 |  |
| 22 | 470xx | normal | 6.12.119-1-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 63696 |  |
| 23 | 470xx | normal | 6.18.65-1-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 63696 |  |
| 24 | 470xx | normal | 6.6.163-1-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 63696 |  |
| 25 | 470xx | normal | 7.3.6-1-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 63696 |  |
| 26 | 470xx | normal | linux-next-nvidia-470xx | — | ❗ failed | 71 | 0 / 0 | 0 | 0 |  |
| 27 | 470xx | normal | linux74-nvidia-470xx | — | ❗ failed | 9 | 0 / 0 | 0 | 0 |  |
| 28 | 470xx | rt | 6.1.192-1-rt72-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 157265 |  |
| 29 | 470xx | rt | 6.12.118-1-rt24-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 63696 |  |
| 30 | 470xx | rt | 6.6.162-1-rt84-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 63696 |  |

## ❗ Failures — fix these first

Full error list in each build's `01-errors.txt`. Excerpt below.

### 470xx / normal / linux-next-nvidia-470xx — ?  (71 errors)

Path: `470xx/normal/linux-next-nvidia-470xx`

```
664: nvidia/nv-pat.c:37:43: error: implicit declaration of function ‘rdmsr’; did you mean ‘rdmsrq’? [-Wimplicit-function-declaration]
670: make[4]: *** [/usr/lib/modules/7.4.0-rc4-next-20261124-1-MANJARO/build/scripts/Makefile.build:321: nvidia/nv-pat.o] Error 1
674: ././common/inc/nv-procfs-utils.h:37:29: error: ‘nv_proc_ops_t’ {aka ‘const struct proc_ops’} has no member named ‘proc_read’; did you mean ‘proc_mmap’?
686: ././common/inc/nv-procfs-utils.h:144:32: error: positional initialization of field in ‘struct’ declared with ‘designated_init’ attribute [-Werror=designated-init]
702: ././common/inc/nv-procfs-utils.h:144:32: error: initialization of ‘loff_t (*)(struct file *, loff_t,  int)’ {aka ‘long long int (*)(struct file *, long long int,  int)’} from incompatible pointer type ‘ssize_t (*)(struct file *, char *, size_t,  loff_t *)’ {aka ‘long int (*)(struct file *, char *, long unsigned int,  long long int *)’} [-Wincompatible-pointer-types]
723: ././common/inc/nv-procfs-utils.h:37:29: error: ‘nv_proc_ops_t’ {aka ‘const struct proc_ops’} has no member named ‘proc_read’; did you mean ‘proc_mmap’?
735: ././common/inc/nv-procfs-utils.h:144:32: error: positional initialization of field in ‘struct’ declared with ‘designated_init’ attribute [-Werror=designated-init]
751: ././common/inc/nv-procfs-utils.h:144:32: error: initialization of ‘loff_t (*)(struct file *, loff_t,  int)’ {aka ‘long long int (*)(struct file *, long long int,  int)’} from incompatible pointer type ‘ssize_t (*)(struct file *, char *, size_t,  loff_t *)’ {aka ‘long int (*)(struct file *, char *, long unsigned int,  long long int *)’} [-Wincompatible-pointer-types]
768: ././common/inc/nv-procfs-utils.h:37:29: error: ‘nv_proc_ops_t’ {aka ‘const struct proc_ops’} has no member named ‘proc_read’; did you mean ‘proc_mmap’?
780: ././common/inc/nv-procfs-utils.h:144:32: error: positional initialization of field in ‘struct’ declared with ‘designated_init’ attribute [-Werror=designated-init]
796: ././common/inc/nv-procfs-utils.h:144:32: error: initialization of ‘loff_t (*)(struct file *, loff_t,  int)’ {aka ‘long long int (*)(struct file *, long long int,  int)’} from incompatible pointer type ‘ssize_t (*)(struct file *, char *, size_t,  loff_t *)’ {aka ‘long int (*)(struct file *, char *, long unsigned int,  long long int *)’} [-Wincompatible-pointer-types]
813: ././common/inc/nv-procfs-utils.h:37:29: error: ‘nv_proc_ops_t’ {aka ‘const struct proc_ops’} has no member named ‘proc_read’; did you mean ‘proc_mmap’?
825: ././common/inc/nv-procfs-utils.h:144:32: error: positional initialization of field in ‘struct’ declared with ‘designated_init’ attribute [-Werror=designated-init]
841: ././common/inc/nv-procfs-utils.h:144:32: error: initialization of ‘loff_t (*)(struct file *, loff_t,  int)’ {aka ‘long long int (*)(struct file *, long long int,  int)’} from incompatible pointer type ‘ssize_t (*)(struct file *, char *, size_t,  loff_t *)’ {aka ‘long int (*)(struct file *, char *, long unsigned int,  long long int *)’} [-Wincompatible-pointer-types]
858: ././common/inc/nv-procfs-utils.h:37:29: error: ‘nv_proc_ops_t’ {aka ‘struct proc_ops’} has no member named ‘proc_read’; did you mean ‘proc_mmap’?
```

### 470xx / normal / linux74-nvidia-470xx — ?  (9 errors)

Path: `470xx/normal/linux74-nvidia-470xx`

```
803: nvidia-drm/nvidia-drm-crtc.c:443:6: error: ‘const struct drm_plane_funcs’ has no member named ‘reset’
808: nvidia-drm/nvidia-drm-crtc.c:443:31: error: ‘drm_atomic_helper_plane_reset’ undeclared here (not in a function); did you mean ‘drm_atomic_helper_page_flip’?
812: nvidia-drm/nvidia-drm-crtc.c:561:6: error: ‘struct drm_crtc_funcs’ has no member named ‘reset’
815: nvidia-drm/nvidia-drm-crtc.c:561:31: error: ‘drm_atomic_helper_crtc_reset’ undeclared here (not in a function); did you mean ‘drm_atomic_helper_check_modeset’?
820: make[4]: *** [/usr/lib/modules/7.4.0-rc4-1-MANJARO/build/scripts/Makefile.build:290: nvidia-drm/nvidia-drm-crtc.o] Error 1
822: make[3]: *** [/usr/lib/modules/7.4.0-rc4-1-MANJARO/build/Makefile:2244: .] Error 2
823: make[2]: *** [/usr/lib/modules/7.4.0-rc4-1-MANJARO/build/Makefile:248: __sub-make] Error 2
825: make[1]: *** [Makefile:248: __sub-make] Error 2
827: make: *** [Makefile:90: modules] Error 2
```

## 🔁 Cross-build warning signatures

Warnings appearing in **more than one build**. Fixing the top signature fixes the most builds at once.

### 🎯 Actionable (driver source)

_None._

### ⚙️ Informational (build system / Makefile)

| # | Builds | Hits | Signature | Branches |
|---|-------:|-----:|-----------|----------|
| 1 | 6 | 6 | `warning: ignoring old recipe for target '<path>'` | 340xx/normal, 340xx/rt |
| 2 | 6 | 6 | `warning: overriding recipe for target '<path>'` | 340xx/normal, 340xx/rt |
| 3 | 4 | 4 | `warning: ignoring old recipe for target 'Module.symvers'` | 340xx/normal |
| 4 | 4 | 4 | `warning: overriding recipe for target 'Module.symvers'` | 340xx/normal |

## 🧩 Unique to one build

Warnings in exactly **one** build. Usually kernel- or config-specific.

_No unique-to-one-build warnings._

---
_End of index. Per-build detail files live in the harvest tree._

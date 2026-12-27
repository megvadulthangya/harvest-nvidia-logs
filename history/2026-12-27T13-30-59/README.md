# Harvest Index — 2026-12-27 13:30:59 

## TL;DR

- **State:** ❗2 failed · 🔍0 suspicious · ⚠23 warnings · ✅24 clean · 🚫1 not-built
- **Action needed (30):**
    - 11 builds · 77 hits · `warning: this use of 'defined' may not be portable [-Wexpansion-to-defined]`
    - 9 builds · 3510 hits · `warning: variable 'aggregate_mask' set but not used [-Wunused-but-set-variable=]`
    - 9 builds · 27 hits · `warning: 'virtual bool DisplayPort::EvoMainLink::setFlushMode()' was hidden [-Woverloaded-virtual=]`
    - … and 27 more (see `## 🔁 Cross-build warning signatures`)
- **Informational:** 4 build-system signature(s) — no driver fix needed
- **Since last run (`2026-12-20T10-12-04`):** ✅0 resolved · 🆕31 new · 🔀0 status changes

## 📊 Changes since 2026-12-20T10-12-04

### ✅ Resolved signatures (0)

_None._

### 🆕 New signatures (31)

- `warning:   LD [M]  /build/sources/nvidia-580xx/normal-kernels/linux61-nvidia-580xx-open/src/nvidia/580.196.11/build/kernel-open/nvidia-peermem.o`
- `warning: 'virtual bool DisplayPort::EvoMainLink::setFlushMode()' was hidden [-Woverloaded-virtual=]`
- `warning: 'virtual void DisplayPort::EvoMainLink::clearFlushMode(unsigned int, bool)' was hidden [-Woverloaded-virtual=]`
- `warning: ignoring return value of 'refcount_sub_and_test' declared with attribute 'warn_unused_result' [-Wunused-result]`
- `warning: no previous prototype for 'libspdm_check_crypto_backend' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_decode_base64' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_ec_check_key' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_ec_get_pub_key' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_ec_set_pub_key' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_encode_base64' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_gen_x509_csr' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_hkdf_sha256_extract_and_expand' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_hkdf_sha384_extract_and_expand' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_hkdf_sha512_extract_and_expand' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_random_seed' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_x509_construct_certificate' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_x509_construct_certificate_stack' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_x509_free' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_x509_get_common_name' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_x509_get_issuer_common_name' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_x509_get_issuer_orgnization_name' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_x509_get_organization_name' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_x509_get_signature_algorithm' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_x509_get_tbs_cert' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'libspdm_x509_stack_free' [-Wmissing-prototypes]`
- `warning: this use of 'defined' may not be portable [-Wexpansion-to-defined]`
- `warning: unused variable 'size' [-Wunused-variable]`
- `warning: variable 'DIDT10Count' set but not used [-Wunused-but-set-variable=]`
- `warning: variable 'aggregate_mask' set but not used [-Wunused-but-set-variable=]`
- `warning: variable 'extDTDCount' set but not used [-Wunused-but-set-variable=]`
- `warning: variable 'i' set but not used [-Wunused-but-set-variable=]`

### 🔀 Status changes (0)

_None._

### ➕ New builds (20)

- `580xx/normal` (14): linux-next-nvidia-580xx, linux-next-nvidia-580xx-open, linux61-nvidia-580xx, linux61-nvidia-580xx-open, linux612-nvidia-580xx, linux612-nvidia-580xx-open, linux618-nvidia-580xx, linux618-nvidia-580xx-open, …
- `580xx/rt`: linux61-rt-nvidia-580xx, linux61-rt-nvidia-580xx-open, linux612-rt-nvidia-580xx, linux612-rt-nvidia-580xx-open, linux66-rt-nvidia-580xx, linux66-rt-nvidia-580xx-open


## Overview

- **Diag root:** `/build/sources`
- **Harvest:**   `/build/harvest`
- **Branches:**  340xx, 390xx, 470xx, 580xx
- **Builds:** 50 — ❗2 failed, 🔍0 suspicious, ⚠23 warn, ✅24 clean, 🚫1 not-built
- **Warning signatures:** 35 total — 30 actionable across multiple builds, 4 informational, 1 unique to one build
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
| 1 | 340xx | normal | 6.1.196-1-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 1 |  |
| 2 | 340xx | normal | 6.12.123-1-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 1 |  |
| 3 | 340xx | normal | 6.18.70-1-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 0 |  |
| 4 | 340xx | normal | 6.6.166-1-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 1 |  |
| 5 | 340xx | normal | 7.3.10-1-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 0 |  |
| 6 | 340xx | normal | 7.4.0-1-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 0 |  |
| 7 | 340xx | normal | 7.4.0-next-20261221-1-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 0 |  |
| 8 | 340xx | rt | 6.1.195-1-rt75-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 1 |  |
| 9 | 340xx | rt | 6.12.122-1-rt27-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 1 |  |
| 10 | 340xx | rt | 6.6.165-1-rt87-MANJARO | 340.108 | ⚠ warnings | 0 | 2 / 2 | 0 | 1 |  |
| 11 | 390xx | normal | 6.1.196-1-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 164941 |  |
| 12 | 390xx | normal | 6.12.123-1-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 13 | 390xx | normal | 6.18.70-1-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 14 | 390xx | normal | 6.6.166-1-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 15 | 390xx | normal | 7.3.10-1-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 16 | 390xx | normal | 7.4.0-1-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 17 | 390xx | normal | 7.4.0-next-20261221-1-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 18 | 390xx | rt | 6.1.195-1-rt75-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 164942 |  |
| 19 | 390xx | rt | 6.12.122-1-rt27-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 20 | 390xx | rt | 6.6.165-1-rt87-MANJARO | 390.157 | ✅ clean | 0 | 0 / 0 | 0 | 94474 |  |
| 21 | 470xx | normal | 6.1.196-1-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 157265 |  |
| 22 | 470xx | normal | 6.12.123-1-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 63696 |  |
| 23 | 470xx | normal | 6.18.70-1-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 63696 |  |
| 24 | 470xx | normal | 6.6.166-1-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 63696 |  |
| 25 | 470xx | normal | 7.3.10-1-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 63696 |  |
| 26 | 470xx | normal | 7.4.0-1-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 63696 |  |
| 27 | 470xx | normal | 7.4.0-next-20261221-1-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 63696 |  |
| 28 | 470xx | rt | 6.1.195-1-rt75-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 157265 |  |
| 29 | 470xx | rt | 6.12.122-1-rt27-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 63696 |  |
| 30 | 470xx | rt | 6.6.165-1-rt87-MANJARO | 470.256.02 | ✅ clean | 0 | 0 / 0 | 0 | 63696 |  |
| 31 | 580xx | normal | 6.1.196-1-MANJARO | 580.196.11 | ✅ clean | 0 | 0 / 0 | 0 | 138003 |  |
| 32 | 580xx | normal | 6.1.196-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 8 / 401 | 0 | 31765 |  |
| 33 | 580xx | normal | 6.12.123-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 1 / 7 | 0 | 47487 |  |
| 34 | 580xx | normal | 6.12.123-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 29 / 428 | 0 | 13774 |  |
| 35 | 580xx | normal | 6.18.70-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 2 / 8 | 0 | 47487 |  |
| 36 | 580xx | normal | 6.18.70-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 29 / 428 | 0 | 13832 |  |
| 37 | 580xx | normal | 6.6.166-1-MANJARO | 580.196.11 | ✅ clean | 0 | 0 / 0 | 0 | 47487 |  |
| 38 | 580xx | normal | 6.6.166-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 7 / 400 | 0 | 12328 |  |
| 39 | 580xx | normal | 7.3.10-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 2 / 8 | 0 | 47487 |  |
| 40 | 580xx | normal | 7.3.10-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 29 / 428 | 0 | 13832 |  |
| 41 | 580xx | normal | 7.4.0-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 2 / 8 | 0 | 47487 |  |
| 42 | 580xx | normal | linux-next-nvidia-580xx | — | ❗ failed | 6 | 1 / 7 | 0 | 0 |  |
| 43 | 580xx | normal | linux-next-nvidia-580xx-open | — | ❗ failed | 11 | 7 / 406 | 0 | 0 |  |
| 44 | 580xx | normal | linux74-580xx-open | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 45 | 580xx | rt | 6.1.195-1-rt75-MANJARO | 580.196.11 | ✅ clean | 0 | 0 / 0 | 0 | 138003 |  |
| 46 | 580xx | rt | 6.1.195-1-rt75-MANJARO | 580.196.11 | ⚠ warnings | 0 | 7 / 400 | 0 | 39186 |  |
| 47 | 580xx | rt | 6.12.122-1-rt27-MANJARO | 580.196.11 | ⚠ warnings | 0 | 1 / 7 | 0 | 47487 |  |
| 48 | 580xx | rt | 6.12.122-1-rt27-MANJARO | 580.196.11 | ⚠ warnings | 0 | 29 / 428 | 0 | 13780 |  |
| 49 | 580xx | rt | 6.6.165-1-rt87-MANJARO | 580.196.11 | ✅ clean | 0 | 0 / 0 | 0 | 47487 |  |
| 50 | 580xx | rt | 6.6.165-1-rt87-MANJARO | 580.196.11 | ⚠ warnings | 0 | 7 / 400 | 0 | 13808 |  |

## ❗ Failures — fix these first

Full error list in each build's `01-errors.txt`. Excerpt below.

### 580xx / normal / linux-next-nvidia-580xx — ?  (6 errors)

Path: `580xx/normal/linux-next-nvidia-580xx`

```
272: nvidia/nv.c:315:5: error: implicit declaration of function ‘rdmsr’; did you mean ‘rdmsrq’? [-Wimplicit-function-declaration]
277: make[4]: *** [/usr/lib/modules/7.4.0-next-20261221-1-MANJARO/build/scripts/Makefile.build:303: nvidia/nv.o] Error 1
279: make[3]: *** [/usr/lib/modules/7.4.0-next-20261221-1-MANJARO/build/Makefile:2256: .] Error 2
280: make[2]: *** [/usr/lib/modules/7.4.0-next-20261221-1-MANJARO/build/Makefile:248: __sub-make] Error 2
282: make[1]: *** [Makefile:248: __sub-make] Error 2
284: make: *** [Makefile:115: modules] Error 2
```

### 580xx / normal / linux-next-nvidia-580xx-open — ?  (11 errors)

Path: `580xx/normal/linux-next-nvidia-580xx-open`

```
6392: nvidia/nv.c:324:5: error: implicit declaration of function ‘rdmsr’; did you mean ‘rdmsrq’? [-Wimplicit-function-declaration]
6397: nvidia/nv-dmabuf.c:1848:15: error: implicit declaration of function ‘dma_buf_map_attachment’; did you mean ‘dma_buf_attach’? [-Wimplicit-function-declaration]
6401: nvidia/nv-dmabuf.c:1848:13: error: assignment to ‘struct sg_table *’ from ‘int’ makes pointer from integer without a cast [-Wint-conversion]
6404: make[5]: *** [/usr/lib/modules/7.4.0-next-20261221-1-MANJARO/build/scripts/Makefile.build:303: nvidia/nv.o] Error 1
6407: nvidia/nv-dmabuf.c:1924:5: error: implicit declaration of function ‘dma_buf_unmap_attachment’ [-Wimplicit-function-declaration]
6410: make[5]: *** [/usr/lib/modules/7.4.0-next-20261221-1-MANJARO/build/scripts/Makefile.build:303: nvidia/nv-dmabuf.o] Error 1
6411: make[4]: *** [/usr/lib/modules/7.4.0-next-20261221-1-MANJARO/build/Makefile:2256: .] Error 2
6412: make[3]: *** [/usr/lib/modules/7.4.0-next-20261221-1-MANJARO/build/Makefile:248: __sub-make] Error 2
6414: make[2]: *** [Makefile:248: __sub-make] Error 2
6416: make[1]: *** [Makefile:115: modules] Error 2
6418: make: *** [Makefile:59: modules] Error 2
```

## 🔁 Cross-build warning signatures

Warnings appearing in **more than one build**. Fixing the top signature fixes the most builds at once.

### 🎯 Actionable (driver source)

| # | Builds | Hits | Signature | Branches |
|---|-------:|-----:|-----------|----------|
| 1 | 11 | 77 | `warning: this use of 'defined' may not be portable [-Wexpansion-to-defined]` | 580xx/normal, 580xx/rt |
| 2 | 9 | 3510 | `warning: variable 'aggregate_mask' set but not used [-Wunused-but-set-variable=]` | 580xx/normal, 580xx/rt |
| 3 | 9 | 27 | `warning: 'virtual bool DisplayPort::EvoMainLink::setFlushMode()' was hidden [-Woverloaded-virtual=]` | 580xx/normal, 580xx/rt |
| 4 | 9 | 27 | `warning: 'virtual void DisplayPort::EvoMainLink::clearFlushMode(unsigned int, bool)' was hidden [-Woverloaded-virtual=]` | 580xx/normal, 580xx/rt |
| 5 | 9 | 9 | `warning: variable 'DIDT10Count' set but not used [-Wunused-but-set-variable=]` | 580xx/normal, 580xx/rt |
| 6 | 9 | 9 | `warning: variable 'extDTDCount' set but not used [-Wunused-but-set-variable=]` | 580xx/normal, 580xx/rt |
| 7 | 9 | 9 | `warning: variable 'i' set but not used [-Wunused-but-set-variable=]` | 580xx/normal, 580xx/rt |
| 8 | 8 | 8 | `warning: unused variable 'size' [-Wunused-variable]` | 580xx/normal, 580xx/rt |
| 9 | 4 | 4 | `warning: no previous prototype for 'libspdm_check_crypto_backend' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 10 | 4 | 4 | `warning: no previous prototype for 'libspdm_decode_base64' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 11 | 4 | 4 | `warning: no previous prototype for 'libspdm_ec_check_key' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 12 | 4 | 4 | `warning: no previous prototype for 'libspdm_ec_get_pub_key' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 13 | 4 | 4 | `warning: no previous prototype for 'libspdm_ec_set_pub_key' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 14 | 4 | 4 | `warning: no previous prototype for 'libspdm_encode_base64' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 15 | 4 | 4 | `warning: no previous prototype for 'libspdm_gen_x509_csr' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 16 | 4 | 4 | `warning: no previous prototype for 'libspdm_hkdf_sha256_extract_and_expand' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 17 | 4 | 4 | `warning: no previous prototype for 'libspdm_hkdf_sha384_extract_and_expand' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 18 | 4 | 4 | `warning: no previous prototype for 'libspdm_hkdf_sha512_extract_and_expand' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 19 | 4 | 4 | `warning: no previous prototype for 'libspdm_random_seed' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 20 | 4 | 4 | `warning: no previous prototype for 'libspdm_x509_construct_certificate' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 21 | 4 | 4 | `warning: no previous prototype for 'libspdm_x509_construct_certificate_stack' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 22 | 4 | 4 | `warning: no previous prototype for 'libspdm_x509_free' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 23 | 4 | 4 | `warning: no previous prototype for 'libspdm_x509_get_common_name' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 24 | 4 | 4 | `warning: no previous prototype for 'libspdm_x509_get_issuer_common_name' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 25 | 4 | 4 | `warning: no previous prototype for 'libspdm_x509_get_issuer_orgnization_name' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 26 | 4 | 4 | `warning: no previous prototype for 'libspdm_x509_get_organization_name' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 27 | 4 | 4 | `warning: no previous prototype for 'libspdm_x509_get_signature_algorithm' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 28 | 4 | 4 | `warning: no previous prototype for 'libspdm_x509_get_tbs_cert' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 29 | 4 | 4 | `warning: no previous prototype for 'libspdm_x509_stack_free' [-Wmissing-prototypes]` | 580xx/normal, 580xx/rt |
| 30 | 3 | 3 | `warning: ignoring return value of 'refcount_sub_and_test' declared with attribute 'warn_unused_result' [-Wunused-result]` | 580xx/normal |

### ⚙️ Informational (build system / Makefile)

| # | Builds | Hits | Signature | Branches |
|---|-------:|-----:|-----------|----------|
| 1 | 6 | 6 | `warning: ignoring old recipe for target '<path>'` | 340xx/normal, 340xx/rt |
| 2 | 6 | 6 | `warning: overriding recipe for target '<path>'` | 340xx/normal, 340xx/rt |
| 3 | 4 | 4 | `warning: ignoring old recipe for target 'Module.symvers'` | 340xx/normal |
| 4 | 4 | 4 | `warning: overriding recipe for target 'Module.symvers'` | 340xx/normal |

## 🧩 Unique to one build

Warnings in exactly **one** build. Usually kernel- or config-specific.

| Build | Hits | Signature |
|-------|-----:|-----------|
| 580xx/normal/6.1.196-1-MANJARO | 1 | `warning:   LD [M]  /build/sources/nvidia-580xx/normal-kernels/linux61-nvidia-580xx-open/src/nvidia/580.196.11/build/kernel-open/nvidia-peermem.o` |

## 🚫 Not built (no make.log)

- `580xx / normal / linux74-580xx-open`

---
_End of index. Per-build detail files live in the harvest tree._

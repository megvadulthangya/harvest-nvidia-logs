# Harvest Index — 2026-12-27 15:18:58 

## TL;DR

- **State:** ❗1 failed · 🔍0 suspicious · ⚠25 warnings · ✅10 clean · 🚫22 not-built
- **Action needed (30):**
    - 18 builds · 18 hits · `warning: variable 'DIDT10Count' set but not used [-Wunused-but-set-variable=]`
    - 18 builds · 18 hits · `warning: variable 'extDTDCount' set but not used [-Wunused-but-set-variable=]`
    - 18 builds · 18 hits · `warning: variable 'i' set but not used [-Wunused-but-set-variable=]`
    - … and 27 more (see `## 🔁 Cross-build warning signatures`)
- **Since last run (`2026-12-20T14-01-05`):** ✅104 resolved · 🆕1 new · 🔀18 status changes

## 📊 Changes since 2026-12-20T14-01-05

### ✅ Resolved signatures (104)

- `warning: 'IMPORT_SGT_STUBS_NEEDED' redefined`
- `warning: 'static' is not at beginning of declaration [-Wold-style-declaration]`
- `warning: Please avoid flushing system-wide workqueues. [-Wattribute-warning]`
- `warning: conflicting types for 'nv_encode_caching' due to enum/integer mismatch; have 'int(pgprot_t *, NvU32,  nv_memory_type_t)' {aka 'int(struct pgprot *, unsigned int,  nv_memory_type_t)'} [-Wenum-int-mismatch]`
- `warning: conflicting types for 'vm_flags_clear'; have 'void(struct vm_area_struct *, vm_flags_t)' {aka 'void(struct vm_area_struct *, long unsigned int)'}`
- `warning: conflicting types for 'vm_flags_set'; have 'void(struct vm_area_struct *, vm_flags_t)' {aka 'void(struct vm_area_struct *, long unsigned int)'}`
- `warning: implicit conversion from 'UvmGpuCachingType' to 'UvmRmGpuCachingType' [-Wenum-conversion]`
- `warning: implicit conversion from 'UvmGpuCompressionType' to 'UvmRmGpuCompressionType' [-Wenum-conversion]`
- `warning: implicit conversion from 'UvmGpuFormatElementBits' to 'UvmRmGpuFormatElementBits' [-Wenum-conversion]`
- `warning: implicit conversion from 'UvmGpuFormatType' to 'UvmRmGpuFormatType' [-Wenum-conversion]`
- `warning: implicit conversion from 'UvmGpuMappingType' to 'UvmRmGpuMappingType' [-Wenum-conversion]`
- `warning: implicit conversion from 'enum <anonymous>' to 'uvm_fault_type_t' [-Wenum-conversion]`
- `warning: implicit conversion from 'uvm_fault_access_type_t' to 'uvm_fault_type_t' [-Wenum-conversion]`
- `warning: implicit conversion from 'uvm_fault_type_t' to 'uvm_fault_access_type_t' [-Wenum-conversion]`
- `warning: no previous prototype for '_raw_q_flush' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'block_map' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'cpu_addr_from_fake' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'exercise_error_forwarding_va' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'fake_membar' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'fake_noop' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'fake_wait_for_idle' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'get_page_sizes' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'map_rm_pt_range' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nv_cap_procfs_init' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nv_destroy_ibmnpu_info' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nv_dma_unmap_sgt' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nv_firmware_path' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nv_get_ibmnpu_chip_id' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nv_get_num_dpaux_instances' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nv_ibmnpu_cache_flush_numa_region' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nv_init_ibmnpu_devices' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nv_init_ibmnpu_info' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nv_load_dma_map_scatterlist' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nv_pci_register_driver' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nv_unregister_ibmnpu_devices' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nvidia_exit_module' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nvidia_init_module' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nvkms_close_common' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nvkms_ioctl_common' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nvkms_open_common' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nvlink_core_exit' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nvlink_core_init' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nvswitch_exit' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'nvswitch_init' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'on_nvq_assert' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'os_mem_copy_custom' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'parse_fault_entry_common' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'random_channel_type' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'random_gpu' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'range_group_range_iter_advance' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'stress_test_all_gpus_in_va' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'test_memset_rm_mem' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'test_ordering' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'test_page_tree_alloc_table' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'test_push_interleaving' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'test_tracker_add_tracker' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'test_tracker_overwrite' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'test_tracking' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'timestamp_on_complete' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'try_get_ptes' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm8_test_check_channel_va_space' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm8_test_flush_deferred_work' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm8_test_get_page_thrashing_policy' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm8_test_get_prefetch_faults_reenable_lapse' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm8_test_range_group_range_count' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm8_test_range_group_range_info' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm8_test_set_page_prefetch_policy' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm8_test_set_page_thrashing_policy' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm8_test_set_prefetch_faults_reenable_lapse' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm8_test_set_prefetch_filtering' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_api_disable_peer_access' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_api_enable_peer_access' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_channel_manager_print_pending_pushes' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_gpu_get_by_uuid_and_swizz_id_locked' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_kepler_mmu_client_id_to_utlb_id_unsupported' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_kepler_mmu_disable_prefetch_faults_unsupported' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_kepler_mmu_enable_prefetch_faults_unsupported' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_kepler_mmu_engine_id_to_type_unsupported' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_mmu_mode_kepler' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_mmu_mode_pascal' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_pascal_fault_buffer_parse_non_replayable_entry_unsupported' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_pascal_mmu_client_id_to_utlb_id' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_pascal_mmu_disable_prefetch_faults' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_pascal_mmu_enable_prefetch_faults' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_volta_access_counter_buffer_entry_clear_valid' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_volta_access_counter_buffer_entry_is_valid' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_volta_access_counter_buffer_entry_size' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_volta_access_counter_buffer_parse_entry' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_volta_disable_access_counter_notifications' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_hal_volta_enable_access_counter_notifications' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_pushbuffer_get_size' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_pushbuffer_update_progress' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_range_group_range_next' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_range_group_range_prev' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_tools_exit' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_tools_init' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'uvm_va_range_remove_gpu_va_space_managed' [-Wmissing-prototypes]`
- `warning: no previous prototype for 'va_block_set_read_duplication_locked' [-Wmissing-prototypes]`
- `warning: this statement may fall through [-Wimplicit-fallthrough=]`
- `warning: unused variable 'device' [-Wunused-variable]`
- `warning: unused variable 'nv_drm_plane_state' [-Wunused-variable]`
- `warning: unused variable 'primary_plane' [-Wunused-variable]`
- `warning: unused variable 'ret' [-Wunused-variable]`
- `warning: unused variable 'status' [-Wunused-variable]`

### 🆕 New signatures (1)

- `warning:  LD [M]  /build/sources/PKGBUILDs/extra/linux66-extramodules/nvidia-580xx-open/src/nvidia/580.196.11/build/kernel-open/nvidia-peermem.o`

### 🔀 Status changes (18)

- `390xx/normal/linux61-nvidia-390xx`: ❗ failed → 🚫 not-built
- `390xx/normal/linux612-nvidia-390xx`: ⚠ warnings → 🚫 not-built
- `390xx/normal/linux618-nvidia-390xx`: ⚠ warnings → 🚫 not-built
- `390xx/normal/linux66-nvidia-390xx`: ⚠ warnings → 🚫 not-built
- `390xx/normal/linux73-nvidia-390xx`: ⚠ warnings → 🚫 not-built
- `390xx/normal/linux74-nvidia-390xx`: ❗ failed → 🚫 not-built
- `390xx/rt/linux61-rt-nvidia-390xx`: ❗ failed → 🚫 not-built
- `390xx/rt/linux612-rt-nvidia-390xx`: ⚠ warnings → 🚫 not-built
- `390xx/rt/linux66-rt-nvidia-390xx`: ⚠ warnings → 🚫 not-built
- `470xx/normal/linux61-nvidia-470xx`: ⚠ warnings → 🚫 not-built
- `470xx/normal/linux612-nvidia-470xx`: ⚠ warnings → 🚫 not-built
- `470xx/normal/linux618-nvidia-470xx`: ⚠ warnings → 🚫 not-built
- `470xx/normal/linux66-nvidia-470xx`: ⚠ warnings → 🚫 not-built
- `470xx/normal/linux73-nvidia-470xx`: ⚠ warnings → 🚫 not-built
- `470xx/normal/linux74-nvidia-470xx`: ⚠ warnings → 🚫 not-built
- `470xx/rt/linux61-rt-nvidia-470xx`: ⚠ warnings → 🚫 not-built
- `470xx/rt/linux612-rt-nvidia-470xx`: ⚠ warnings → 🚫 not-built
- `470xx/rt/linux66-rt-nvidia-470xx`: ⚠ warnings → 🚫 not-built


## Overview

- **Diag root:** `/build/sources`
- **Harvest:**   `/build/harvest`
- **Branches:**  390xx, 470xx, 580xx, 580xx-open, nvidia, nvidia-open
- **Builds:** 58 — ❗1 failed, 🔍0 suspicious, ⚠25 warn, ✅10 clean, 🚫22 not-built
- **Warning signatures:** 31 total — 30 actionable across multiple builds, 0 informational, 1 unique to one build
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
| 1 | 390xx | normal | linux61-nvidia-390xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 2 | 390xx | normal | linux612-nvidia-390xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 3 | 390xx | normal | linux618-nvidia-390xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 4 | 390xx | normal | linux66-nvidia-390xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 5 | 390xx | normal | linux73-nvidia-390xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 6 | 390xx | normal | linux74-nvidia-390xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 7 | 390xx | rt | linux61-rt-nvidia-390xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 8 | 390xx | rt | linux612-rt-nvidia-390xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 9 | 390xx | rt | linux618-rt-nvidia-390xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 10 | 390xx | rt | linux66-rt-nvidia-390xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 11 | 470xx | normal | linux61-nvidia-470xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 12 | 470xx | normal | linux612-nvidia-470xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 13 | 470xx | normal | linux618-nvidia-470xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 14 | 470xx | normal | linux66-nvidia-470xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 15 | 470xx | normal | linux73-nvidia-470xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 16 | 470xx | normal | linux74-nvidia-470xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 17 | 470xx | rt | linux61-rt-nvidia-470xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 18 | 470xx | rt | linux612-rt-nvidia-470xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 19 | 470xx | rt | linux618-rt-nvidia-470xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 20 | 470xx | rt | linux66-rt-nvidia-470xx | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 21 | 580xx | normal | 6.1.196-1-MANJARO | 580.196.11 | ✅ clean | 0 | 0 / 0 | 0 | 138003 |  |
| 22 | 580xx | normal | 6.12.123-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 1 / 7 | 0 | 47487 |  |
| 23 | 580xx | normal | 6.18.70-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 2 / 8 | 0 | 47487 |  |
| 24 | 580xx | normal | 6.6.166-1-MANJARO | 580.196.11 | ✅ clean | 0 | 0 / 0 | 0 | 47487 |  |
| 25 | 580xx | normal | 7.3.10-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 2 / 8 | 0 | 47487 |  |
| 26 | 580xx | normal | 7.4.0-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 2 / 8 | 0 | 47487 |  |
| 27 | 580xx | rt | 6.1.195-1-rt75-MANJARO | 580.196.11 | ✅ clean | 0 | 0 / 0 | 0 | 138003 |  |
| 28 | 580xx | rt | 6.12.122-1-rt27-MANJARO | 580.196.11 | ⚠ warnings | 0 | 1 / 7 | 0 | 47487 |  |
| 29 | 580xx | rt | 6.6.165-1-rt87-MANJARO | 580.196.11 | ✅ clean | 0 | 0 / 0 | 0 | 47487 |  |
| 30 | 580xx-open | normal | 6.1.196-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 7 / 400 | 0 | 33594 |  |
| 31 | 580xx-open | normal | 6.12.123-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 29 / 428 | 0 | 9941 |  |
| 32 | 580xx-open | normal | 6.18.70-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 29 / 428 | 0 | 13832 |  |
| 33 | 580xx-open | normal | 6.6.166-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 8 / 401 | 0 | 9556 |  |
| 34 | 580xx-open | normal | 7.3.10-1-MANJARO | 580.196.11 | ⚠ warnings | 0 | 29 / 428 | 0 | 13832 |  |
| 35 | 580xx-open | normal | linux74-nvidia-580xx-open | — | ❗ failed | 8 | 29 / 428 | 0 | 0 |  |
| 36 | 580xx-open | rt | 6.1.195-1-rt75-MANJARO | 580.196.11 | ⚠ warnings | 0 | 7 / 400 | 0 | 39176 |  |
| 37 | 580xx-open | rt | 6.12.122-1-rt27-MANJARO | 580.196.11 | ⚠ warnings | 0 | 29 / 428 | 0 | 13751 |  |
| 38 | 580xx-open | rt | 6.6.165-1-rt87-MANJARO | 580.196.11 | ⚠ warnings | 0 | 7 / 400 | 0 | 13799 |  |
| 39 | nvidia | normal | 6.1.196-1-MANJARO | 620.85.02 | ✅ clean | 0 | 0 / 0 | 0 | 134400 |  |
| 40 | nvidia | normal | 6.12.123-1-MANJARO | 620.85.02 | ✅ clean | 0 | 0 / 0 | 0 | 45355 |  |
| 41 | nvidia | normal | 6.18.70-1-MANJARO | 620.85.02 | ⚠ warnings | 0 | 1 / 1 | 0 | 45355 |  |
| 42 | nvidia | normal | 6.6.166-1-MANJARO | 620.85.02 | ✅ clean | 0 | 0 / 0 | 0 | 45355 |  |
| 43 | nvidia | normal | 7.3.10-1-MANJARO | 620.85.02 | ⚠ warnings | 0 | 1 / 1 | 0 | 45355 |  |
| 44 | nvidia | normal | 7.4.0-1-MANJARO | 620.85.02 | ⚠ warnings | 0 | 1 / 1 | 0 | 45355 |  |
| 45 | nvidia | rt | 6.1.195-1-rt75-MANJARO | 620.85.02 | ✅ clean | 0 | 0 / 0 | 0 | 134400 |  |
| 46 | nvidia | rt | 6.12.122-1-rt27-MANJARO | 620.85.02 | ✅ clean | 0 | 0 / 0 | 0 | 45355 |  |
| 47 | nvidia | rt | 6.6.165-1-rt87-MANJARO | 620.85.02 | ✅ clean | 0 | 0 / 0 | 0 | 45355 |  |
| 48 | nvidia | rt | linux618-rt-nvidia | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |
| 49 | nvidia-open | normal | 6.1.196-1-MANJARO | 620.85.02 | ⚠ warnings | 0 | 3 / 3 | 0 | 38339 |  |
| 50 | nvidia-open | normal | 6.12.123-1-MANJARO | 620.85.02 | ⚠ warnings | 0 | 3 / 3 | 0 | 11884 |  |
| 51 | nvidia-open | normal | 6.18.70-1-MANJARO | 620.85.02 | ⚠ warnings | 0 | 3 / 3 | 0 | 11884 |  |
| 52 | nvidia-open | normal | 6.6.166-1-MANJARO | 620.85.02 | ⚠ warnings | 0 | 3 / 3 | 0 | 11884 |  |
| 53 | nvidia-open | normal | 7.3.10-1-MANJARO | 620.85.02 | ⚠ warnings | 0 | 3 / 3 | 0 | 11884 |  |
| 54 | nvidia-open | normal | 7.4.0-1-MANJARO | 620.85.02 | ⚠ warnings | 0 | 3 / 3 | 0 | 11884 |  |
| 55 | nvidia-open | rt | 6.1.195-1-rt75-MANJARO | 620.85.02 | ⚠ warnings | 0 | 3 / 3 | 0 | 38340 |  |
| 56 | nvidia-open | rt | 6.12.122-1-rt27-MANJARO | 620.85.02 | ⚠ warnings | 0 | 3 / 3 | 0 | 11884 |  |
| 57 | nvidia-open | rt | 6.6.165-1-rt87-MANJARO | 620.85.02 | ⚠ warnings | 0 | 3 / 3 | 0 | 11884 |  |
| 58 | nvidia-open | rt | linux618-rt-nvidia-open | — | 🚫 not-built | 0 | 0 / 0 | 0 | 0 |  |

## ❗ Failures — fix these first

Full error list in each build's `01-errors.txt`. Excerpt below.

### 580xx-open / normal / linux74-nvidia-580xx-open — ?  (8 errors)

Path: `580xx-open/normal/linux74-nvidia-580xx-open`

```
6601: nvidia-uvm/uvm_hmm.c:3974:29: error: ‘VM_SPECIAL’ undeclared (first use in this function)
6605: nvidia-uvm/uvm_hmm.c:3976:12: error: implicit declaration of function ‘is_vm_hugetlb_page’ [-Wimplicit-function-declaration]
6608: make[5]: *** [/usr/lib/modules/7.4.0-1-MANJARO/build/scripts/Makefile.build:290: nvidia-uvm/uvm_hmm.o] Error 1
6610: make[4]: *** [/usr/lib/modules/7.4.0-1-MANJARO/build/Makefile:2247: .] Error 2
6611: make[3]: *** [/usr/lib/modules/7.4.0-1-MANJARO/build/Makefile:248: __sub-make] Error 2
6613: make[2]: *** [Makefile:248: __sub-make] Error 2
6615: make[1]: *** [Makefile:115: modules] Error 2
6617: make: *** [Makefile:59: modules] Error 2
```

## 🔁 Cross-build warning signatures

Warnings appearing in **more than one build**. Fixing the top signature fixes the most builds at once.

### 🎯 Actionable (driver source)

| # | Builds | Hits | Signature | Branches |
|---|-------:|-----:|-----------|----------|
| 1 | 18 | 18 | `warning: variable 'DIDT10Count' set but not used [-Wunused-but-set-variable=]` | 580xx-open/normal, 580xx-open/rt, nvidia-open/normal, nvidia-open/rt |
| 2 | 18 | 18 | `warning: variable 'extDTDCount' set but not used [-Wunused-but-set-variable=]` | 580xx-open/normal, 580xx-open/rt, nvidia-open/normal, nvidia-open/rt |
| 3 | 18 | 18 | `warning: variable 'i' set but not used [-Wunused-but-set-variable=]` | 580xx-open/normal, 580xx-open/rt, nvidia-open/normal, nvidia-open/rt |
| 4 | 10 | 70 | `warning: this use of 'defined' may not be portable [-Wexpansion-to-defined]` | 580xx-open/normal, 580xx-open/rt, 580xx/normal, 580xx/rt |
| 5 | 9 | 3510 | `warning: variable 'aggregate_mask' set but not used [-Wunused-but-set-variable=]` | 580xx-open/normal, 580xx-open/rt |
| 6 | 9 | 27 | `warning: 'virtual bool DisplayPort::EvoMainLink::setFlushMode()' was hidden [-Woverloaded-virtual=]` | 580xx-open/normal, 580xx-open/rt |
| 7 | 9 | 27 | `warning: 'virtual void DisplayPort::EvoMainLink::clearFlushMode(unsigned int, bool)' was hidden [-Woverloaded-virtual=]` | 580xx-open/normal, 580xx-open/rt |
| 8 | 9 | 9 | `warning: unused variable 'size' [-Wunused-variable]` | 580xx-open/normal, 580xx-open/rt |
| 9 | 6 | 6 | `warning: ignoring return value of 'refcount_sub_and_test' declared with attribute 'warn_unused_result' [-Wunused-result]` | 580xx/normal, nvidia/normal |
| 10 | 5 | 5 | `warning: no previous prototype for 'libspdm_check_crypto_backend' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 11 | 5 | 5 | `warning: no previous prototype for 'libspdm_decode_base64' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 12 | 5 | 5 | `warning: no previous prototype for 'libspdm_ec_check_key' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 13 | 5 | 5 | `warning: no previous prototype for 'libspdm_ec_get_pub_key' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 14 | 5 | 5 | `warning: no previous prototype for 'libspdm_ec_set_pub_key' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 15 | 5 | 5 | `warning: no previous prototype for 'libspdm_encode_base64' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 16 | 5 | 5 | `warning: no previous prototype for 'libspdm_gen_x509_csr' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 17 | 5 | 5 | `warning: no previous prototype for 'libspdm_hkdf_sha256_extract_and_expand' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 18 | 5 | 5 | `warning: no previous prototype for 'libspdm_hkdf_sha384_extract_and_expand' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 19 | 5 | 5 | `warning: no previous prototype for 'libspdm_hkdf_sha512_extract_and_expand' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 20 | 5 | 5 | `warning: no previous prototype for 'libspdm_random_seed' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 21 | 5 | 5 | `warning: no previous prototype for 'libspdm_x509_construct_certificate' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 22 | 5 | 5 | `warning: no previous prototype for 'libspdm_x509_construct_certificate_stack' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 23 | 5 | 5 | `warning: no previous prototype for 'libspdm_x509_free' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 24 | 5 | 5 | `warning: no previous prototype for 'libspdm_x509_get_common_name' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 25 | 5 | 5 | `warning: no previous prototype for 'libspdm_x509_get_issuer_common_name' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 26 | 5 | 5 | `warning: no previous prototype for 'libspdm_x509_get_issuer_orgnization_name' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 27 | 5 | 5 | `warning: no previous prototype for 'libspdm_x509_get_organization_name' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 28 | 5 | 5 | `warning: no previous prototype for 'libspdm_x509_get_signature_algorithm' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 29 | 5 | 5 | `warning: no previous prototype for 'libspdm_x509_get_tbs_cert' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |
| 30 | 5 | 5 | `warning: no previous prototype for 'libspdm_x509_stack_free' [-Wmissing-prototypes]` | 580xx-open/normal, 580xx-open/rt |

### ⚙️ Informational (build system / Makefile)

_None._

## 🧩 Unique to one build

Warnings in exactly **one** build. Usually kernel- or config-specific.

| Build | Hits | Signature |
|-------|-----:|-----------|
| 580xx-open/normal/6.6.166-1-MANJARO | 1 | `warning:  LD [M]  /build/sources/PKGBUILDs/extra/linux66-extramodules/nvidia-580xx-open/src/nvidia/580.196.11/build/kernel-open/nvidia-peermem.o` |

## 🚫 Not built (no make.log)

- `390xx / normal / linux61-nvidia-390xx`
- `470xx / normal / linux61-nvidia-470xx`
- `390xx / rt / linux61-rt-nvidia-390xx`
- `470xx / rt / linux61-rt-nvidia-470xx`
- `390xx / normal / linux612-nvidia-390xx`
- `470xx / normal / linux612-nvidia-470xx`
- `390xx / rt / linux612-rt-nvidia-390xx`
- `470xx / rt / linux612-rt-nvidia-470xx`
- `390xx / normal / linux618-nvidia-390xx`
- `470xx / normal / linux618-nvidia-470xx`
- `nvidia / rt / linux618-rt-nvidia`
- `390xx / rt / linux618-rt-nvidia-390xx`
- `470xx / rt / linux618-rt-nvidia-470xx`
- `nvidia-open / rt / linux618-rt-nvidia-open`
- `390xx / normal / linux66-nvidia-390xx`
- `470xx / normal / linux66-nvidia-470xx`
- `390xx / rt / linux66-rt-nvidia-390xx`
- `470xx / rt / linux66-rt-nvidia-470xx`
- `390xx / normal / linux73-nvidia-390xx`
- `470xx / normal / linux73-nvidia-470xx`
- `390xx / normal / linux74-nvidia-390xx`
- `470xx / normal / linux74-nvidia-470xx`

---
_End of index. Per-build detail files live in the harvest tree._

## ⚠ EOL / Out-of-sync packages

| Package | Repo version | Manjaro version | Status |
|---------|--------------|-----------------|--------|
| `nvidia-390xx-utils` | 390.157-34 | — | not-in-manjaro |
| `nvidia-390xx-dkms` | — | — | not-in-manjaro |
| `nvidia-470xx-utils` | 470.256.02-23 | — | not-in-manjaro |
| `nvidia-470xx-dkms` | — | — | not-in-manjaro |
| `linux618-rt` | — | — | not-in-manjaro |


## Chain diff for `sptm`

### `24A5355q` (iOS 27.0 beta 1)  →  `24A5370h` (iOS 27.0 beta 2)

- Source version: `800.0.0.502.1` → `819.0.0.502.1`
- File size: 1146912 → 1196064 bytes (+49152)
- Entry point: `0xfffffff02709c388` → `0xfffffff0270a0388`
- Total embedded strings: 2325 → 2339

**Segment/section size changes**

| segment,section | before | after | delta |
|---|---|---|---|
| `__BOOTDATA` | 81920 | 98304 | +16384 |
| `__BOOTDATA,__data` | 81920 | 98304 | +16384 |
| `__DATA_CONST,__const` | 26672 | 29712 | +3040 |
| `__TEXT` | 81920 | 98304 | +16384 |
| `__TEXT,__cstring` | 75875 | 80993 | +5118 |
| `__TEXT_EXEC` | 376832 | 393216 | +16384 |
| `__TEXT_EXEC,__text` | 358412 | 365292 | +6880 |


**Heuristic function/code-block diff** (`__text` segmented on return-instruction boundaries, compared by instruction-mnemonic skeleton hash — renamed/moved-but-identical blocks count as unchanged, any opcode-level edit counts as removed+added):

- Blocks before: 510, after: 509
- Unchanged blocks: 265
- Removed/changed-away blocks: 245
- Added/changed-into blocks: 244

#### Recovered identifiers (likely function/field names, `__func__` literals): 36 removed, 1 added

<details><summary>Removed (36)</summary>


- `-` `allowed_permissions`
- `-` `array_fte`
- `-` `avncr_fte`
- `-` `commpage_region_size`
- `-` `commpage_region_start`
- `-` `current_perms`
- `-` `current_type`
- `-` `current_vmid`
- `-` `iommu_refcnt`
- `-` `is_user_mapping`
- `-` `leaf_pt_fte`
- `-` `mapping_refcnt`
- `-` `max_level`
- `-` `nested_refcnt`
- `-` `new_perms`
- `-` `new_type`
- `-` `old_ro_refcnt`
- `-` `old_wx_refcnt`
- `-` `page_flags`
- `-` `page_fte`
- `-` `prev_perms`
- `-` `pt_fte`
- `-` `read_refcnt`
- `-` `ro_refcnt`
- `-` `root_level`
- `-` `root_table_flags`
- `-` `shared_root_pt_fte`
- `-` `sk_flags`
- `-` `sptm_root_table_paddr`
- `-` `stage2_root_pt_fte`
- `-` `surt_frame_fte`
- `-` `type_id_to_string`
- `-` `user_refcnt`
- `-` `vncr_fte`
- `-` `write_exec_refcnt`
- `-` `wx_refcnt`

</details>

<details><summary>Added (1)</summary>


- `+` `sptm_output_area`

</details>

#### Recovered ALL_CAPS identifiers (enum / state / command constants): 0 removed, 4 added

<details><summary>Added (4)</summary>


- `+` `INVALID_FRAME_TYPE`
- `+` `SPTM_FUNCTIONID_OUTPUT_AREA`
- `+` `VIOLATION_CPU_NOT_INITIALIZED`
- `+` `VIOLATION_INVALID_CPU_LOGICAL_ID`

</details>

#### Other short identifiers: 2 removed, 1 added

<details><summary>Removed (2)</summary>


- `-` `allocated`
- `-` `type`

</details>

<details><summary>Added (1)</summary>


- `+` `cpu`

</details>

#### Panic / diagnostic format strings: 29 removed, 105 added

<details><summary>Removed (29)</summary>


- `-` `%s: %p length is greater than %u pages (%llu)`
- `-` `%s: %u is not a valid type ID (valid type IDs are 0 - %u)`
- `-` `%s: Attempted to register a IO range %p %u with invalid type %u`
- `-` `%s: Attempted to register an empty IO range %p %u`
- `-` `%s: Attempted to register managed page as an IO range %p %u`
- `-` `%s: Attempted to register unaligned IO range %p %u`
- `-` `%s: Child table FTE has not been acquired %p %u %d`
- `-` `%s: Frame expected to have been acquired has not been acquired %p %u %d`
- `-` `%s: Frame expected to have been acquired has not been acquired %p %u %d %d`
- `-` `%s: IO PADDR does not have an associated PAPT address %p %d`
- `-` `%s: IOMMU %s (%d): Non-refcounted frame found while attempting to modify refcnt %p %u`
- `-` `%s: IOMMU %s (%d): Unexpected frame found while attempting to modify refcnt %p %u`
- `-` `%s: Invalid Execution Mode permissions for type %d`
- `-` `%s: Parent table FTE has not been acquired %p %u %d`
- `-` `%s: Type %d is not a CPU root table or XNU_SUBPAGE_USER_ROOT_TABLES.`
- `-` `%s: Type %d is not a CPU root table.`
- `-` `%s: Type %u is not available on this system`
- `-` `%s: Type (%d) class of FTE (%p) does not match the type class of the type-specific-data trying to be retrieved: actual (%d) != requested (%d).`
- `-` `%s: incompatible page table type 0x%hhx found in page table %p`
- `-` `%s: invalid root table type %hhu for PA 0x%llx`
- `-` `%s: pmap-io-range %u has a length (0x%llx) that is not page-aligned. sig: %c%c%c%c, addr: 0x%llx, wimg: 0x%x`
- `-` `%s: pmap-io-range %u has an address (0x%llx) that is not page-aligned. sig: %c%c%c%c, len: 0x%llx, wimg: 0x%x`
- `-` `%s: pmap-io-range %u overlaps with managed physical memory. sig: %c%c%c%c, addr: 0x%llx, len: 0x%llx, wimg: 0x%x`
- `-` `%s: pmap-io-range %u wraps around. sig: %c%c%c%c, addr: 0x%llx, len: 0x%llx, wimg: 0x%x`
- `-` `%s: retyping from XNU_IOMMU but not to XNU_DEFAULT %u`
- `-` `%s: sptm_pmap_io_ranges %u (addr: %#llx len: %#llx) and %u (addr: %#llx len: %#llx) overlap.`
- `-` `%s: wrong frame type for SPTM CTRR protected page tables: %d`
- `-` `%s: wrong frame type for page tables: %d`
- `-` `%s: xnu ro pagetable page #%d is not SPTM owned, but %x`

</details>

<details><summary>Added (105)</summary>


- `+` `%s(%s:%d) - array_fte(%p), array_pa(%#llx), array_fte->type(%s), in_flight_ops(%u)
`
- `+` `%s(%s:%d) - array_fte->type(%s), array_pa(%#llx)
`
- `+` `%s(%s:%d) - child_pt_fte(%p), child_pt_fte->type(%s), mapping_refcnt(%d), nested_refcnt(%d)
`
- `+` `%s(%s:%d) - child_pt_fte(%p), child_pt_fte->type(%s), mapping_refcnt(%u), nested_refcnt(%u)
`
- `+` `%s(%s:%d) - cur_mapping_data(%p), page_fte->type(%s), prev_pte(%#llx), pte_template(%#llx), new_perms(%u), current_perms(%u)
`
- `+` `%s(%s:%d) - cur_mapping_data(%p), page_fte->type(%s), prev_pte(%#llx), pte_template(%#llx), options(%#x)
`
- `+` `%s(%s:%d) - fte(%p), fte->type(%s), asid(%u)
`
- `+` `%s(%s:%d) - fte(%p), fte->type(%s), current_iommu(%u)
`
- `+` `%s(%s:%d) - fte(%p), fte->type(%s), current_type(%s), calling_domain(%u), owner_domain(%u)
`
- `+` `%s(%s:%d) - fte(%p), fte->type(%s), mapping_refcnt(%u)
`
- `+` `%s(%s:%d) - fte(%p), fte->type(%s), new_type(%s), mapping_refcnt(%u)
`
- `+` `%s(%s:%d) - fte(%p), fte->type(%s), new_type(%s), mapping_refcnt(%u), nested_refcnt(%u)
`
- `+` `%s(%s:%d) - fte(%p), fte->type(%s), new_type(%s), read_refcnt(%d)
`
- `+` `%s(%s:%d) - fte(%p), fte->type(%s), new_type(%s), retype_params(%#llx)
`
- `+` `%s(%s:%d) - fte(%p), fte->type(%s), new_type(%s), write_exec_refcnt(%d)
`
- `+` `%s(%s:%d) - fte(%p), fte->type(%s), paddr(%#llx), current_iommu(%u), mapping_type(%u)
`
- `+` `%s(%s:%d) - fte(%p), new_type(%s), allocated(%u)
`
- `+` `%s(%s:%d) - fte(%p), new_type(%s), fte_tsd->iommu_id(%u), iommu_refcnt(%u)
`
- `+` `%s(%s:%d) - fte(%p), new_type(%s), page_flags(%u), read_refcnt(%d)
`
- `+` `%s(%s:%d) - fte(%p), new_type(%s), read_refcnt(%d)
`
- `+` `%s(%s:%d) - fte(%p), new_type(%s), user_refcnt(%u)
`
- `+` `%s(%s:%d) - fte(%p), new_type(%s), write_exec_refcnt(%d)
`
- `+` `%s(%s:%d) - fte(%p), paddr(%#llx), fte->type(%s), fte->in_flight_ops(%u)
`
- `+` `%s(%s:%d) - fte->type(%s), type(%s)
`
- `+` `%s(%s:%d) - iommu_id(%u), fte(%p), fte->type(%s)
`
- `+` `%s(%s:%d) - is_user_mapping(%u), new_perms(%u), page_fte->type(%s)
`
- `+` `%s(%s:%d) - leaf_pt_fte(%p), leaf_pt_fte->type(%s), prev_pte(%#llx), pte_template(%#llx)
`
- `+` `%s(%s:%d) - metadata->fte(%p), metadata->fte.type(%s), in_flight_ops(%u)
`
- `+` `%s(%s:%d) - new_type(%s)
`
- `+` `%s(%s:%d) - paddr(%#llx), fte(%p), fte->type(%s), current_iommu(%u), allowed_permissions(%u), mapping_type(%u)
`
- `+` `%s(%s:%d) - paddr(%#llx), fte(%p), fte->type(%s), new_type(%s)
`
- `+` `%s(%s:%d) - paddr(%#llx), fte->type(%s), current_type(%s), new_type(%s)
`
- `+` `%s(%s:%d) - paddr(%#llx), fte->type(%s), new_type(%s)
`
- `+` `%s(%s:%d) - paddr(%#llx), page_fte(%p), page_fte->type(%s)
`
- `+` `%s(%s:%d) - page_fte(%p), page_fte->type(%s)
`
- `+` `%s(%s:%d) - page_fte(%p), page_fte->type(%s), in_flight_ops(%u)
`
- `+` `%s(%s:%d) - page_fte(%p), page_fte->type(%s), new_perms(%u), new_pte(%#llx), vaddr(%#llx)
`
- `+` `%s(%s:%d) - page_fte(%p), page_fte->type(%s), prev_pte(%#llx), pte_template(%#llx)
`
- `+` `%s(%s:%d) - page_paddr(%#llx), page_fte(%p), page_fte->type(%s), root_pt_fte->type(%s), vaddr(%#llx)
`
- `+` `%s(%s:%d) - prev_perms(%u), new_perms(%u), prev_pte(%#llx), new_pte(%#llx), page_fte->type(%s)
`
- `+` `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_ro_refcnt(%d)
`
- `+` `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_ro_refcnt(%d), wx_refcnt(%u)
`
- `+` `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_wx_refcnt(%d)
`
- `+` `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), old_wx_refcnt(%d), ro_refcnt(%u)
`
- `+` `%s(%s:%d) - pt_fte(%p), fte(%p), fte->type(%s), prev_perms(%u), new_perms(%u)
`
- `+` `%s(%s:%d) - pt_fte(%p), pt_fte->type(%s), level(%u), root_pt_fte->type(%s), vaddr(%#llx)
`
- `+` `%s(%s:%d) - pt_fte(%p), pt_fte->type(%s), pt_fte->in_flight_ops(%u), vaddr(%#llx), level(%u)
`
- `+` `%s(%s:%d) - root_pt_fte(%p), child_pt_paddr(%#llx), parent_pt_fte->type(%s), child_pt_fte->type(%s)
`
- `+` `%s(%s:%d) - root_pt_fte(%p), child_pt_paddr(%#llx), root_pt_fte->type(%s), child_pt_fte->type(%s)
`
- `+` `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s)
`
- `+` `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), aligned_vaddr(%#llx), target_level(%u), va_size(%#llx)
`
- `+` `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), attr_idx(%u), va_size(%#llx), start_vaddr(%#llx), end_vaddr(%#llx)
`
- `+` `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), attr_idx(%u), vaddr(%#llx), pagezero_size(%#llx)
`
- `+` `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), child_pt_fte(%p), child_pt_fte->type(%s)
`
- `+` `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), in_flight_ops(%u)
`
- `+` `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), leaf_pt_fte->type(%s), page_fte->type(%s), vaddr(%#llx), new_pte(%#llx)
`
- `+` `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), level(%u), attr_idx(%u), root_level(%u), max_level(%u)
`
- `+` `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), pt_fte(%p), pt_fte->type(%s), vaddr(%#llx), level(%u)
`
- `+` `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), ptep(%p), *ptep(%#llx), vaddr(%#llx)
`
- `+` `%s(%s:%d) - root_pt_fte(%p), root_pt_fte->type(%s), vaddr(%#llx), commpage_region_start(%#llx), commpage_region_size(%#llx), root_table_flags(%#x)
`
- `+` `%s(%s:%d) - root_pt_fte(%p), sptm_root_table_paddr(%#llx), root_pt_fte->type(%s), vaddr(%#llx), target_level(%u)
`
- `+` `%s(%s:%d) - root_pt_fte->type(%s), leaf_pt_fte->type(%s), page_fte->type(%s), new_pte(%#llx)
`
- `+` `%s(%s:%d) - scratch_io_buffer_pages[%d](%#llx), fte(%p), fte->type(%s)
`
- `+` `%s(%s:%d) - shared_root_pt_fte(%p), shared_root_pt_fte->type(%s)
`
- `+` `%s(%s:%d) - shared_root_pt_fte(%p), shared_root_pt_fte->type(%s), in_flight_ops(%u)
`
- `+` `%s(%s:%d) - sk_flags(%u), new_type(%s)
`
- `+` `%s(%s:%d) - stage2_root_pt_fte(%p), stage2_root_pt_fte->type(%s)
`
- `+` `%s(%s:%d) - stage2_root_pt_fte(%p), stage2_root_pt_fte->type(%s), in_flight_ops(%u)
`
- `+` `%s(%s:%d) - stage2_root_pt_fte(%p), stage2_root_pt_fte->type(%s), vmid(%u), current_vmid(%u)
`
- `+` `%s(%s:%d) - surt_frame(%#llx), surt_frame_fte->type(%s)
`
- `+` `%s(%s:%d) - surt_frame_fte(%p), surt_frame_fte->type(%s), in_flight_ops(%u)
`
- `+` `%s(%s:%d) - tte(%#llx), level(%u), pt_paddr(%#llx), vaddr(%#llx), pt_fte->type(%s), root_pt_fte->type(%s)
`
- `+` `%s(%s:%d) - vncr_paddr(%#llx), avncr_paddr(%#llx), vncr_fte(%p), vncr_fte->type(%s), avncr_fte(%p), avncr_fte->type(%s)
`
- `+` `%s: Attempted to register IO range (%s) sig: %c%c%c%c, addr: 0x%llx with invalid type %s`
- `+` `%s: Attempted to register an empty IO range (%s) sig: %c%c%c%c, addr: 0x%llx`
- `+` `%s: Attempted to register managed page as an IO range (%s) sig: %c%c%c%c, addr: 0x%llx, len: 0x%llx`
- `+` `%s: Attempted to register unaligned IO range (%s) sig: %c%c%c%c, addr: 0x%llx, len: 0x%llx`
- `+` `%s: Child table FTE has not been acquired %p %s %u`
- `+` `%s: Frame expected to have been acquired has not been acquired %p %s %u`
- `+` `%s: Frame expected to have been acquired has not been acquired %p %s %u %u`
- `+` `%s: IO PADDR does not have an associated PAPT address %p %s`
- `+` `%s: IOMMU %s (%d): Non-refcounted frame found while attempting to modify refcnt %p %s`
- `+` `%s: IOMMU %s (%d): Unexpected frame found while attempting to modify refcnt %p %s`
- `+` `%s: Invalid Execution Mode permissions for type %s`
- `+` `%s: Logical ID for cpu %p (%d) does not match array index %d`
- `+` `%s: Number of IO pages exhausted registering (%s) sig: %c%c%c%c, addr: 0x%llx`
- `+` `%s: Number of IO ranges exhausted registering (%s) sig: %c%c%c%c, addr: 0x%llx`
- `+` `%s: Parent table FTE has not been acquired %p %s %u`
- `+` `%s: Scratch page not configured for cpu %p (ID %d)`
- `+` `%s: Type %s is not a CPU root table or XNU_SUBPAGE_USER_ROOT_TABLES.`
- `+` `%s: Type %s is not a CPU root table.`
- `+` `%s: Type %s is not available on this system`
- `+` `%s: Type (%s) class of FTE (%p) does not match the type class of the type-specific-data trying to be retrieved: actual (%d) != requested (%d).`
- `+` `%s: incompatible page table type %s found in page table %p`
- `+` `%s: invalid root table type %s for PA 0x%llx`
- `+` `%s: pmap-io-range %u (%s) has a length (0x%llx) that is not page-aligned. sig: %c%c%c%c, addr: 0x%llx, wimg: 0x%x`
- `+` `%s: pmap-io-range %u (%s) has an address (0x%llx) that is not page-aligned. sig: %c%c%c%c, len: 0x%llx, wimg: 0x%x`
- `+` `%s: pmap-io-range %u (%s) overlaps with managed physical memory. sig: %c%c%c%c, addr: 0x%llx, len: 0x%llx, wimg: 0x%x`
- `+` `%s: pmap-io-range %u (%s) wraps around. sig: %c%c%c%c, addr: 0x%llx, len: 0x%llx, wimg: 0x%x`
- `+` `%s: pmap-io-range (%s) sig: %c%c%c%c, addr: 0x%llx, length 0x%llx is greater than %u pages`
- `+` `%s: retyping from XNU_IOMMU but not to XNU_DEFAULT %s`
- `+` `%s: sptm_pmap_io_ranges %u (%s, sig: %c%c%c%c, addr: %#llx len: %#llx) and %u (%s, sig: %c%c%c%c, addr: %#llx len: %#llx) overlap.`
- `+` `%s: wrong frame type for SPTM CTRR protected page tables: %s`
- `+` `%s: wrong frame type for page tables: %s`
- `+` `%s: xnu ro pagetable page #%d is not SPTM owned, but %s`

</details>

#### Other text strings: 35 removed, 5 added

<details><summary>Removed (35)</summary>


- `-` `&metadata->fte`
- `-` `50`
- `-` `SPTM-800.0.0.502.1|2026-05-27:22:40:51.319138|`
- `-` `array_fte->in_flight_ops`
- `-` `array_fte->type`
- `-` `avncr_fte->type`
- `-` `calling_domain(sptm_cpu_data_ptr_fast())`
- `-` `child_pt_fte->type`
- `-` `cpt_mapcnt_load(&child_pt_tsd->mapping_refcnt)`
- `-` `current_type_params->owner_domain`
- `-` `fte->in_flight_ops`
- `-` `fte->type`
- `-` `fte_tsd->iommu_id`
- `-` `metadata->fte.type`
- `-` `page_fte->in_flight_ops`
- `-` `page_fte->type`
- `-` `parent_pt_fte->type`
- `-` `pt_attr_pagezero_size(root_pt_fte->cpu_root_table.attr_idx)`
- `-` `pt_fte->in_flight_ops`
- `-` `pt_fte->type`
- `-` `rc16_load(&child_pt_tsd->nested_refcnt)`
- `-` `retype_params_U.raw_U`
- `-` `root_pt_fte->cpu_root_table.attr_idx`
- `-` `root_pt_fte->in_flight_ops`
- `-` `root_pt_fte->type`
- `-` `scratch_io_buffer_pages[i]`
- `-` `shared_root_pt_fte->in_flight_ops`
- `-` `shared_root_pt_fte->type`
- `-` `sptm_get_va_size(root_pt_fte)`
- `-` `stage2_root_pt_fte->in_flight_ops`
- `-` `stage2_root_pt_fte->type`
- `-` `stage2_root_pt_tsd->vmid`
- `-` `surt_frame_fte->in_flight_ops`
- `-` `surt_frame_fte->type`
- `-` `vncr_fte->type`

</details>

<details><summary>Added (5)</summary>


- `+` `64`
- `+` `SPTM-819.0.0.502.1|2026-06-15:23:34:08.118957|`
- `+` `dynamic iboot`
- `+` `relaxed-rw-protections`
- `+` `static edt`

</details>


---

### `24A5370h` (iOS 27.0 beta 2)  →  `24A5380h` (iOS 27.0 beta 3)

- Source version: `819.0.0.502.1` → `820.0.8.0.0`
- File size: 1196064 → 1196064 bytes (+0)
- Entry point: `0xfffffff0270a0388` → `0xfffffff0270a0388`
- Total embedded strings: 2339 → 2339

**Segment/section size changes**

| segment,section | before | after | delta |
|---|---|---|---|
| `__TEXT,__cstring` | 80993 | 80987 | -6 |
| `__TEXT_EXEC,__text` | 365292 | 365288 | -4 |


**Heuristic function/code-block diff** (`__text` segmented on return-instruction boundaries, compared by instruction-mnemonic skeleton hash — renamed/moved-but-identical blocks count as unchanged, any opcode-level edit counts as removed+added):

- Blocks before: 509, after: 511
- Unchanged blocks: 483
- Removed/changed-away blocks: 26
- Added/changed-into blocks: 28

#### Other text strings: 1 removed, 1 added

<details><summary>Removed (1)</summary>


- `-` `SPTM-819.0.0.502.1|2026-06-15:23:34:08.118957|`

</details>

<details><summary>Added (1)</summary>


- `+` `SPTM-820.0.8|2026-06-26:21:27:04.769007|`

</details>


**Note:** file size unchanged.


---

### `24A5380h` (iOS 27.0 beta 3)  →  `24A5390f` (iOS 27.0 beta 4)

- Source version: `820.0.8.0.0` → `820.0.16.0.0`
- File size: 1196064 → 1196064 bytes (+0)
- Entry point: `0xfffffff0270a0388` → `0xfffffff0270a0388`
- Total embedded strings: 2339 → 2345

**Segment/section size changes**

| segment,section | before | after | delta |
|---|---|---|---|
| `__DATA_CONST,__const` | 29712 | 29744 | +32 |
| `__TEXT,__cstring` | 80987 | 81213 | +226 |
| `__TEXT_EXEC,__text` | 365288 | 365264 | -24 |


**Heuristic function/code-block diff** (`__text` segmented on return-instruction boundaries, compared by instruction-mnemonic skeleton hash — renamed/moved-but-identical blocks count as unchanged, any opcode-level edit counts as removed+added):

- Blocks before: 511, after: 509
- Unchanged blocks: 501
- Removed/changed-away blocks: 10
- Added/changed-into blocks: 8

#### Recovered identifiers (likely function/field names, `__func__` literals): 2 removed, 1 added

<details><summary>Removed (2)</summary>


- `-` `event_type_to_string`
- `-` `state_to_string`

</details>

<details><summary>Added (1)</summary>


- `+` `tlbi_info_for_tlbi_asid`

</details>

#### Recovered ALL_CAPS identifiers (enum / state / command constants): 0 removed, 7 added

<details><summary>Added (7)</summary>


- `+` `INVALID_DISPATCH_STATE`
- `+` `INVALID_EVENT_TYPE`
- `+` `INVALID_VECTOR_TYPE`
- `+` `SPTM_VECTOR_FIQ`
- `+` `SPTM_VECTOR_IRQ`
- `+` `SPTM_VECTOR_SERROR`
- `+` `SPTM_VECTOR_SYNC`

</details>

#### Panic / diagnostic format strings: 6 removed, 5 added

<details><summary>Removed (6)</summary>


- `-` `%s: %u is not a valid dispatch event type (valid dispatch event types are 0 - %u)`
- `-` `%s: %u is not a valid dispatch state (valid dispatch states are 0 - %u)`
- `-` `%s: AMCC cache has been enabled unexpectedly`
- `-` `%s: Invalid exception vector type: %u`
- `-` `%s: Unexpected current_hop %llu`
- `-` `%s: lock group %u %s region has been locked unexpectedly`

</details>

<details><summary>Added (5)</summary>


- `+` `%s: AMCC cache enabled unexpectedly: lock_group=%u aperture=%u plane=%u addr=%#llx read=%#x masked=%#x expected=%#x`
- `+` `%s: Invalid exception vector type: %s (%u) (current_hop=%llu, dispatch_state=%s)`
- `+` `%s: Provided CTXID %d does not fit in the ASID field`
- `+` `%s: Unexpected current_hop %llu (vector_type=%s (%u), dispatch_state=%s)`
- `+` `%s: lock group %u %s region has been locked unexpectedly (write_disabled=%d locked=%d)`

</details>

#### Other text strings: 1 removed, 2 added

<details><summary>Removed (1)</summary>


- `-` `SPTM-820.0.8|2026-06-26:21:27:04.769007|`

</details>

<details><summary>Added (2)</summary>


- `+` `SPTM-820.0.16|2026-07-10:21:28:53.721404|`
- `+` `internal-isa-vm-allowed`

</details>


**Note:** file size unchanged.


---

### `24A5390f` (iOS 27.0 beta 4)  →  `24A5424a` (iOS 27.0 beta 5)

- Source version: `820.0.16.0.0` → `820.0.22.0.0`
- File size: 1196064 → 1196064 bytes (+0)
- Entry point: `0xfffffff0270a0388` → `0xfffffff0270a0388`
- Total embedded strings: 2345 → 2447

**Segment/section size changes**

| segment,section | before | after | delta |
|---|---|---|---|
| `__DATA_CONST,__const` | 29744 | 31472 | +1728 |
| `__LATE_CONST,__late_const` | 460856 | 460864 | +8 |
| `__TEXT,__cstring` | 81213 | 85410 | +4197 |
| `__TEXT_EXEC,__text` | 365264 | 374548 | +9284 |


**Heuristic function/code-block diff** (`__text` segmented on return-instruction boundaries, compared by instruction-mnemonic skeleton hash — renamed/moved-but-identical blocks count as unchanged, any opcode-level edit counts as removed+added):

- Blocks before: 509, after: 530
- Unchanged blocks: 470
- Removed/changed-away blocks: 39
- Added/changed-into blocks: 60

#### Source files referenced (file/module list): 0 removed, 2 added

<details><summary>Added (2)</summary>


- `+` `cputrace.c`
- `+` `cputrace_validation.c`

</details>

#### Recovered identifiers (likely function/field names, `__func__` literals): 1 removed, 40 added

<details><summary>Removed (1)</summary>


- `-` `start_dva_offset`

</details>

<details><summary>Added (40)</summary>


- `+` `cputrace_bootstrap`
- `+` `cputrace_get_carveout_size_mib`
- `+` `cputrace_get_cluster_id`
- `+` `cputrace_pa_get_stream_base`
- `+` `cputrace_va_get_stream_base`
- `+` `cputrace_va_locked_frame_lock`
- `+` `cputrace_va_locked_frame_unlock`
- `+` `cputrace_va_locked_region_add`
- `+` `cputrace_va_locked_region_remove`
- `+` `frame_paddr`
- `+` `frame_vaddr`
- `+` `hib_validate_io_buffer_page`
- `+` `iommu_bootstrap_alloc_frames_type`
- `+` `iommu_set_page_pinned_state`
- `+` `new_frame_paddr`
- `+` `region_size`
- `+` `region_start`
- `+` `set_page_pinned_state`
- `+` `sptm_cputrace_hib_wake`
- `+` `sptm_cputrace_set_base`
- `+` `sptm_cputrace_start`
- `+` `sptm_cputrace_stop`
- `+` `sptm_cputrace_va_deinit`
- `+` `sptm_cputrace_va_frame_lock`
- `+` `sptm_cputrace_va_frame_unlock`
- `+` `sptm_cputrace_va_init`
- `+` `sptm_cputrace_va_set_base`
- `+` `sptm_cputrace_va_start`
- `+` `sptm_cputrace_va_stop`
- `+` `sptm_t8110dart_sk_tlbi_request`
- `+` `t8110dart_read_dapf_reg`
- `+` `t8110dart_verify_sid_config`
- `+` `t8110dart_verify_sid_shadow_config`
- `+` `va_region_id`
- `+` `validate_cputrace_pa_buffer`
- `+` `validate_cputrace_strm_base_id`
- `+` `validate_cputrace_va_buffer`
- `+` `validate_cputrace_va_frame_vaddr`
- `+` `validate_cputrace_va_region_id`
- `+` `validate_sptm_cputrace_mode`

</details>

#### Recovered ALL_CAPS identifiers (enum / state / command constants): 0 removed, 26 added

<details><summary>Added (26)</summary>


- `+` `CPUTRACE`
- `+` `SPTM_CPUTRACE_ENDPOINTID_IS_MODE`
- `+` `SPTM_CPUTRACE_ENDPOINTID_PA_CRV_ADDR`
- `+` `SPTM_CPUTRACE_ENDPOINTID_PA_CRV_SIZE`
- `+` `SPTM_CPUTRACE_ENDPOINTID_PA_SET_BASE`
- `+` `SPTM_CPUTRACE_ENDPOINTID_PA_START`
- `+` `SPTM_CPUTRACE_ENDPOINTID_PA_STOP`
- `+` `SPTM_CPUTRACE_ENDPOINTID_VA_DEINIT`
- `+` `SPTM_CPUTRACE_ENDPOINTID_VA_FRM_LOCK`
- `+` `SPTM_CPUTRACE_ENDPOINTID_VA_FRM_UNLOCK`
- `+` `SPTM_CPUTRACE_ENDPOINTID_VA_INIT`
- `+` `SPTM_CPUTRACE_ENDPOINTID_VA_SET_BASE`
- `+` `SPTM_CPUTRACE_ENDPOINTID_VA_START`
- `+` `SPTM_CPUTRACE_ENDPOINTID_VA_STOP`
- `+` `VIOLATION_CPUTRACE_MODE_MISMATCH`
- `+` `VIOLATION_CPUTRACE_PA_BUFFER`
- `+` `VIOLATION_CPUTRACE_STRM_BASE`
- `+` `VIOLATION_CPUTRACE_VA_BUFFER`
- `+` `VIOLATION_CPUTRACE_VA_DEINITIALIZED`
- `+` `VIOLATION_CPUTRACE_VA_FRAME`
- `+` `VIOLATION_CPUTRACE_VA_INITIALIZED`
- `+` `VIOLATION_CPUTRACE_VA_RACE`
- `+` `VIOLATION_CPUTRACE_VA_REGION`
- `+` `VIOLATION_CPUTRACE_VA_TYPE`
- `+` `VIOLATION_CPUTRACE_VA_UNMAPPED`
- `+` `VIOLATION_T8110_DART_SID_TRANSLATION_DISABLED`

</details>

#### Assert/require condition strings (literal C boolean expressions — a changed one means the logic of a check changed): 0 removed, 15 added

<details><summary>Added (15)</summary>


- `+` `%s: assert '!(paddr >> PROD_TRC_STRM_BASE_ADDR_SIZE)' failed.`
- `+` `%s: assert '!(region_size & SPTM_PAGE_MASK)' failed.`
- `+` `%s: assert '!(region_start & SPTM_PAGE_MASK)' failed.`
- `+` `%s: assert '!(size_limit >> PROD_TRC_STRM_BASE_VALID_BASE)' failed.`
- `+` `%s: assert '!__builtin_add_overflow(carveout_start_paddr, carveout_size, &carveout_end_paddr)' failed.`
- `+` `%s: assert '!__builtin_add_overflow(cputrace_instance->initialized_count, 1, &cputrace_instance->initialized_count)' failed.`
- `+` `%s: assert '!__builtin_add_overflow(region_size, SPTM_PAGE_SIZE, &region_size)' failed.`
- `+` `%s: assert '!__builtin_add_overflow(region_start, region_size, &region_end)' failed.`
- `+` `%s: assert '!__builtin_sub_overflow(cputrace_instance->initialized_count, 1, &cputrace_instance->initialized_count)' failed.`
- `+` `%s: assert '(!region_start) == (!region_size)' failed.`
- `+` `%s: assert 'carveout_size' failed.`
- `+` `%s: assert 'carveout_start_paddr' failed.`
- `+` `%s: assert 'cluster_id < CPUTRACE_NB_CLUSTERS' failed.`
- `+` `%s: assert 'nb_units' failed.`
- `+` `%s: assert 'region_size >= SPTM_PAGE_SIZE' failed.`

</details>

#### Panic / diagnostic format strings: 1 removed, 16 added

<details><summary>Removed (1)</summary>


- `-` `%s: dart %p (%s:%u): DART instance %u: Attempt to modify locked reg %p 0x%08x->0x%08x`

</details>

<details><summary>Added (16)</summary>


- `+` `%s(%s:%d) - fte(%p), fte->type(%s), flags(%u), action(%u)
`
- `+` `%s(%s:%d) - fte(%p), fte->type(%s), fte->in_flight_ops(%u), action(%u)
`
- `+` `%s(%s:%d) - fte(%p), fte->type(%s), policy(%u), action(%u)
`
- `+` `%s: Frame expected to have been acquired shared has not been acquired shared %p %s %u`
- `+` `%s: Only CPUTrace is allowed to call %s() with type %u - %s/%s`
- `+` `%s: carveout_nb_frames %#llx %#llx does not fit in an unsigned int.`
- `+` `%s: cluster not deinitialized before hibernating.`
- `+` `%s: clusters not deinitialized before hibernating.`
- `+` `%s: dart %p (%s:%u): DART instance %u: Attempt to modify locked reg at offset %x 0x%08x->0x%08x`
- `+` `%s: dart %p (%s:%u): DART instance %u: HW reported num_sids %u exceeds T8110_DART_MAX_SIDS %u`
- `+` `%s: dart %p (%s:%u): DART instance %u: SID %u: 3-level translation with noncompliant dead mappings and flush-by-DVA is unsupported on pre-Gen3 DARTs`
- `+` `%s: dart %p (%s:%u): DART instance %u: SID_CONFIG[%u] 0x%08x does not match shadow 0x%08x`
- `+` `%s: dart %p (%s:%u): DART instance %u: TTBR[%u] 0x%08x does not match shadow 0x%08x`
- `+` `%s: dart %p (%s:%u): DART instance %u: max_sid %#x doesn't match with the rest %#x`
- `+` `%s: invalid bootstrap frames type %s, expected SPTM_IOMMU_BOOTSTRAP or XNU_CPUTRACE_PA_BUFFER.`
- `+` `%s: non-canonical or unaligned output address %#llx`

</details>

#### Other text strings: 1 removed, 6 added

<details><summary>Removed (1)</summary>


- `-` `SPTM-820.0.16|2026-07-10:21:28:53.721404|`

</details>

<details><summary>Added (6)</summary>


- `+` `(&cputrace_instance->va_guard)`
- `+` `SPTM-820.0.22|2026-08-10:00:29:30.429102|`
- `+` `apt-carveout-size-mb`
- `+` `cputrace_get_cluster_id()`
- `+` `cputrace_instance->initialized_count`
- `+` `cputrace_mode_bits()`

</details>


**Note:** file size unchanged.


---

### `24A5424a` (iOS 27.0 beta 5)  →  `24A437` (iOS 27.0 (release))

- Source version: `820.0.22.0.0` → `820.0.22.0.0`
- File size: 1196064 → 1196064 bytes (+0)
- Entry point: `0xfffffff0270a0388` → `0xfffffff0270a0388`
- Total embedded strings: 2447 → 2447

**Segment/section size changes**

| segment,section | before | after | delta |
|---|---|---|---|
| `__TEXT_EXEC,__text` | 374548 | 374704 | +156 |


**Heuristic function/code-block diff** (`__text` segmented on return-instruction boundaries, compared by instruction-mnemonic skeleton hash — renamed/moved-but-identical blocks count as unchanged, any opcode-level edit counts as removed+added):

- Blocks before: 530, after: 530
- Unchanged blocks: 507
- Removed/changed-away blocks: 23
- Added/changed-into blocks: 23

#### Other text strings: 1 removed, 1 added

<details><summary>Removed (1)</summary>


- `-` `SPTM-820.0.22|2026-08-10:00:29:30.429102|`

</details>

<details><summary>Added (1)</summary>


- `+` `SPTM-820.0.22|2026-08-08:13:24:32.076410|`

</details>


**Note:** file size unchanged.


---

### `24A437` (iOS 27.0 (release))  →  `24B5099f` (iOS 27.1 beta 1)

- Source version: `820.0.22.0.0` → `820.40.23.0.0`
- File size: 1196064 → 1212448 bytes (+16384)
- Entry point: `0xfffffff0270a0388` → `0xfffffff0270a0388`
- Total embedded strings: 2447 → 2470

**Segment/section size changes**

| segment,section | before | after | delta |
|---|---|---|---|
| `__DATA_CONST,__const` | 31472 | 31488 | +16 |
| `__TEXT,__cstring` | 85410 | 86462 | +1052 |
| `__TEXT_EXEC` | 393216 | 409600 | +16384 |
| `__TEXT_EXEC,__text` | 374704 | 377748 | +3044 |


**Heuristic function/code-block diff** (`__text` segmented on return-instruction boundaries, compared by instruction-mnemonic skeleton hash — renamed/moved-but-identical blocks count as unchanged, any opcode-level edit counts as removed+added):

- Blocks before: 530, after: 533
- Unchanged blocks: 486
- Removed/changed-away blocks: 44
- Added/changed-into blocks: 47

#### Recovered identifiers (likely function/field names, `__func__` literals): 0 removed, 6 added

<details><summary>Added (6)</summary>


- `+` `enforce_no_hib_latch`
- `+` `sptm_allow_vm_isa_internal_guests`
- `+` `sptm_is_iuou_or_iuos_device`
- `+` `uat_dekker_gate_lock`
- `+` `uat_dekkerlock_lock`
- `+` `uat_sync_outer_tlb_sapt_flush`

</details>

#### Recovered ALL_CAPS identifiers (enum / state / command constants): 0 removed, 2 added

<details><summary>Added (2)</summary>


- `+` `VIOLATION_NVME_ILLEGAL_HIBERNATION_QUEUE_LATCH`
- `+` `VIOLATION_T8110_DART_UNGANG_GAPF_RACE`

</details>

#### Other short identifiers: 1 removed, 1 added

<details><summary>Removed (1)</summary>


- `-` `wrprot`

</details>

<details><summary>Added (1)</summary>


- `+` `iuos`

</details>

#### Panic / diagnostic format strings: 1 removed, 10 added

<details><summary>Removed (1)</summary>


- `-` `%s(%s:%d) - fte(%p), new_type(%s), page_flags(%u), read_refcnt(%d)
`

</details>

<details><summary>Added (10)</summary>


- `+` `%s(%s:%d) - fte(%p), new_type(%s), page_flags(%u), read_refcnt(%d) iommu_read_refcnt(%u)
`
- `+` `%s: %s: iommu_read_refcnt (0x%hhx) > read_refcnt(0x%x) for FTE %p`
- `+` `%s: Failed to verify TLBI`
- `+` `%s: The GMMU TLBI verification register should be 8B-aligned`
- `+` `%s: UAT Dekker gate acquisition timed out after %llu ns (spun for %llu cycles)`
- `+` `%s: UAT Dekker lock acquisition timed out after %llu ns (spun for %llu cycles)`
- `+` `%s: dart %p (%s:%u): relaxed_rw_protections and allow_pte_remap are not supported together`
- `+` `%s: gmmu-tlbi-verification-bit (%llu) is unset or out of range [0, 63]`
- `+` `%s: unexpected size %u for property '%s'`
- `+` `%s: verify-gmmu-tlbis-at-sync is enabled but gmmu-tlbi-verification-reg is not set`

</details>

#### Other text strings: 2 removed, 8 added

<details><summary>Removed (2)</summary>


- `-` `0x4B1D000000000002ULL`
- `-` `SPTM-820.0.22|2026-08-08:13:24:32.076410|`

</details>

<details><summary>Added (8)</summary>


- `+` `/chosen/manifest-properties`
- `+` `0x4B1D000000000003ULL`
- `+` `SPTM-820.40.23|2026-09-27:19:59:11.633384|`
- `+` `gmmu-tlbi-verification-bit`
- `+` `gmmu-tlbi-verification-reg`
- `+` `hib_header_copy->handoffPageCount < HIB_HANDOFF_PAGECOUNT_LIMIT`
- `+` `internal-use-only-unit`
- `+` `verify-gmmu-tlbis-at-sync`

</details>


---

### `24B5099f` (iOS 27.1 beta 1)  →  `24B115` (iOS 27.1 (release))

- Source version: `820.40.23.0.0` → `820.40.24.0.0`
- File size: 1212448 → 1212448 bytes (+0)
- Entry point: `0xfffffff0270a0388` → `0xfffffff0270a0388`
- Total embedded strings: 2470 → 2473

**Segment/section size changes**

| segment,section | before | after | delta |
|---|---|---|---|
| `__TEXT,__cstring` | 86462 | 86646 | +184 |
| `__TEXT_EXEC,__text` | 377748 | 379240 | +1492 |


**Heuristic function/code-block diff** (`__text` segmented on return-instruction boundaries, compared by instruction-mnemonic skeleton hash — renamed/moved-but-identical blocks count as unchanged, any opcode-level edit counts as removed+added):

- Blocks before: 533, after: 533
- Unchanged blocks: 524
- Removed/changed-away blocks: 9
- Added/changed-into blocks: 9

#### Recovered identifiers (likely function/field names, `__func__` literals): 0 removed, 1 added

<details><summary>Added (1)</summary>


- `+` `sptm_t8110dart_skip_disable_clock_protection_write`

</details>

#### Panic / diagnostic format strings: 0 removed, 1 added

<details><summary>Added (1)</summary>


- `+` `%s: dart %p (%s:%u): Inconsistent unganged clock protection configuration`

</details>

#### Other text strings: 1 removed, 2 added

<details><summary>Removed (1)</summary>


- `-` `SPTM-820.40.23|2026-09-27:19:59:11.633384|`

</details>

<details><summary>Added (2)</summary>


- `+` `(&dart_gapf_ungang_map[state->gapf_ungang_map_index].lock)`
- `+` `SPTM-820.40.24|2026-10-03:14:50:35.671934|`

</details>


**Note:** file size unchanged.


---

### `24B115` → `24B119`: **identical binary** (same size, same strings, same code blocks) — no changes.

---

### `24B119` → `24B156`: **identical binary** (same size, same strings, same code blocks) — no changes.

---

### `24B156` (iOS 27.1.2 (release))  →  `24C5037i` (iOS 27.2 beta 1)

- Source version: `820.40.24.0.0` → `820.60.12.0.0`
- File size: 1212448 → 1212448 bytes (+0)
- Entry point: `0xfffffff0270a0388` → `0xfffffff0270a0388`
- Total embedded strings: 2473 → 2480

**Segment/section size changes**

| segment,section | before | after | delta |
|---|---|---|---|
| `__TEXT,__cstring` | 86646 | 86880 | +234 |
| `__TEXT_EXEC,__text` | 379240 | 380332 | +1092 |


**Heuristic function/code-block diff** (`__text` segmented on return-instruction boundaries, compared by instruction-mnemonic skeleton hash — renamed/moved-but-identical blocks count as unchanged, any opcode-level edit counts as removed+added):

- Blocks before: 533, after: 534
- Unchanged blocks: 517
- Removed/changed-away blocks: 16
- Added/changed-into blocks: 17

#### Recovered identifiers (likely function/field names, `__func__` literals): 0 removed, 2 added

<details><summary>Added (2)</summary>


- `+` `sptm_prepare_region_for_remapping`
- `+` `sptm_remap_region_rnx`

</details>

#### Recovered ALL_CAPS identifiers (enum / state / command constants): 0 removed, 1 added

<details><summary>Added (1)</summary>


- `+` `SPTM_FUNCTIONID_REMAP_REGION_RNX`

</details>

#### Panic / diagnostic format strings: 1 removed, 3 added

<details><summary>Removed (1)</summary>


- `-` `%s: dart %p (%s:%u): SID %u leaf page table flags present in level %hhu page table entry %#zx: 0x%016llx`

</details>

<details><summary>Added (3)</summary>


- `+` `%s(%s:%d) - papt_start(%#llx), num_mappings(%u), flags(%#x)
`
- `+` `%s: (range %s): no primary range found for requested alias at phys %p, size %u`
- `+` `%s: (range %s): reserved VA range must not have a physical address`

</details>

#### Other text strings: 1 removed, 3 added

<details><summary>Removed (1)</summary>


- `-` `SPTM-820.40.24|2026-10-03:14:50:35.671934|`

</details>

<details><summary>Added (3)</summary>


- `+` `SPTM-820.60.12|2026-10-24:01:08:56.464194|`
- `+` `target_papt.num_mappings`
- `+` `target_papt.start`

</details>


**Note:** file size unchanged.


---

### `24C5037i` → `24C5049d`: **identical binary** (same size, same strings, same code blocks) — no changes.

---

### `24C5049d` → `24C5058a`: **identical binary** (same size, same strings, same code blocks) — no changes.

---

### `24C5058a` → `24C65`: **identical binary** (same size, same strings, same code blocks) — no changes.

---

### `24C65` → `24C69`: **identical binary** (same size, same strings, same code blocks) — no changes.

---

# Ayanam1 Research

**SPTM / TXM Comparative Research — iOS 27.0–27.3**

A research repository dedicated to the comparative analysis of Apple's Secure Page Table Monitor (SPTM) and related TXM components across iOS versions.

## Overview

This project documents research, structural comparisons, and differences observed between selected iOS 27.x firmware versions.

The primary goal is to maintain a structured record of changes across SPTM/TXM-related components, including extracted data, comparison reports, and supporting analysis tools.

## Firmware Metadata Comparison

The [SPTM firmware metadata report](reports/sptm-firmware-metadata/) compares Image4 container sizes and SHA-256 digests across selected iPhone 17 Pro Max, iPhone 18 Pro Max, and iPhone Duo builds. It also includes a same-build comparison with the iPhone 14 family.

## Repository Structure

```text
Ayanam1-Research/
├── data/
│   └── cache/
├── reports/
├── tools/
├── .gitignore
├── LICENSE
└── README.md
```

| Directory | Description |
|---|---|
| `data/cache/` | Cached research data and intermediate analysis artifacts. |
| `reports/` | Research reports and comparison results. |
| `tools/` | Scripts and utilities used during analysis. |

## Research Scope

- SPTM component comparison
- TXM-related structural analysis
- Firmware version differences
- Binary and metadata inspection
- Documentation of observed changes

## Supported Firmware Range

| Platform | Versions |
|---|---|
| iOS | 27.0–27.3 |

The repository focuses on comparative research across this version range. Not every component or version is necessarily covered.

## Methodology

The research workflow may include:

1. Firmware component extraction.
2. Identification of relevant SPTM/TXM artifacts.
3. Structural and metadata comparison.
4. Documentation of observed differences.
5. Preservation of reproducible analysis artifacts where possible.

## Disclaimer

This repository is intended for educational and security research purposes.

It does not contain Apple's proprietary firmware as a licensed distribution, nor does it imply affiliation with or endorsement by Apple Inc.

All findings should be independently verified against the corresponding firmware versions.

## License

The analysis scripts in `tools/` are licensed under the MIT License.

This license does not extend to Apple's proprietary software, firmware, or intellectual property.

---

**Ayanam1 Research**  
*Independent iOS Security Research*

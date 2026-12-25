# SPTM Firmware Metadata Comparison

This report compares the sizes and SHA-256 digests of complete SPTM Image4 (`.im4p`) files from iOS 27.1 through iOS 27.3 beta 1. AppleDB calls the first 27.3 beta `27.3 beta`, build `24C5037i`. The sample includes public releases, betas, and release candidates.

| Model | Product identifier | Builds with IPSWs |
| --- | --- | ---: |
| iPhone 17 Pro Max | `iPhone18,2` | 8 |
| iPhone 18 Pro Max (US) | `iPhone19,3` | 8 |
| iPhone 18 Pro Max (Global) | `iPhone19,7` | 8 |
| iPhone Duo | `iPhone19,4` | 4 |

Twenty IPSW sources cover 28 model and build combinations. The US and Global iPhone 18 Pro Max share their IPSW sources in this sample. AppleDB lists no sources for iPhone Duo builds `24A94229` and `24A94232` and lists only OTA sources for `24B91016`. Those three builds are outside the IPSW sample.

## Results

Eight of the 190 unordered pairs share both size and SHA-256 digest. The other 182 differ in both. For each of the iPhone 17 Pro Max and iPhone 18 Pro Max, the SPTM digest stays the same across the iOS 27.2 RC, iOS 27.2, and iOS 27.2.1 builds in this sample. The Duo build has the same digest across its 27.2 and 27.2.1 releases. The sampled beta builds show container changes.

### Same-build check with the iPhone 14 family

The iPhone 14 family is a separate check on build `24C5037i`. Its four files are recorded in [iphone14-beta1.csv](iphone14-beta1.csv) and excluded from the 190 longitudinal comparisons.

| Models with a shared SHA-256 | SPTM file | Bytes | SHA-256 prefix |
| --- | --- | ---: | --- |
| iPhone 14 and 14 Plus | `sptm.t8110.release.im4p` | 203,350 | `55f4e2e1f1ee` |
| iPhone 14 Pro and 14 Pro Max | `sptm.t8120.release.im4p` | 203,758 | `e206e9068843` |
| iPhone 17 Pro Max | `sptm.t8150.release.im4p` | 217,213 | `5ffab81c1c3a` |
| iPhone 18 Pro Max (US and Global) and iPhone Duo | `sptm.t8160.release.im4p` | 208,557 | `cb74b88f84f6` |

Each table row has a distinct digest. The iPhone 18 Pro Max and Duo also use the same firmware filename on iOS 27.2 and 27.2.1, where their digests differ. These comparisons measure the complete IM4P containers. A digest difference alone cannot identify a behavioral change.

## Data and reproduction

- [sources.csv](sources.csv) lists the build, version, target models, and remote IPSW URL for each source. The source metadata comes from this [AppleDB snapshot](https://github.com/littlebyteorg/appledb/commit/a25e59c7c653e5048648adf814ca5edef9b37587).
- [manifest.csv](manifest.csv) records one file per source with the full SHA-256 digest and size in bytes.
- [pairs.csv](pairs.csv) lists each pair once. The `left` and `right` columns refer to `archive_group` in the manifest. The `delta_bytes` column subtracts the left size from the right size.

With PowerShell and [ipsw](https://github.com/blacktop/ipsw) installed, run these commands from this report directory:

```powershell
$root = Join-Path (Get-Location) 'firmware'
foreach ($source in (Import-Csv .\sources.csv)) {
    $out = Join-Path $root $source.build
    ipsw extract --remote --pattern '(?i)(?:^|/)sptm[^/]*\.im4p$' --output $out $source.url
    if ($LASTEXITCODE -ne 0) { throw "Extraction failed for $($source.build)" }
}
.\Compare-Sptm.ps1 -InputRoot $root
```

The iPhone 14 check uses the same extraction pattern with the URLs listed in its CSV, followed by `Get-FileHash -Algorithm SHA256`. The extraction downloads only matching SPTM files. The local `firmware/` directory is excluded from Git.

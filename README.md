# sptm-txm-diff

A static diff of Apple's **SPTM** (Secure Page Table Monitor) and **TXM**
(Trusted Execution Monitor) binaries for `iPhone14,7` (A15, SoC `t8110`)
across the whole available iOS 27 build chain — from `27.0 beta 1` to
`27.2.1`.

Both binaries are release-build Mach-O arm64e images **with no symbol
table**, so this repository is a set of scripts plus already-computed
reports that recover as much reliable information as possible (function
names from `__FUNCTION__` literals in `assert()/require()` calls, the list of
source files, assert conditions, embedded build versions) and supplement it
with a heuristic quantitative code diff (Capstone + mnemonic-based block
hashing).

## Where to start

See **[`reports/00_SUMMARY.md`](reports/00_SUMMARY.md)** — a chain-wide
summary table, the list of steps with byte-for-byte identical files, and an
alphabetical dictionary of every recovered identifier.

Then:

- [`reports/sptm_chain_diff.md`](reports/sptm_chain_diff.md) — a detailed
  step-by-step diff of SPTM.
- [`reports/txm_chain_diff.md`](reports/txm_chain_diff.md) — the same for
  TXM.
- [`reports/METHODOLOGY.md`](reports/METHODOLOGY.md) — exactly how function
  names were recovered, how the build order was determined, and an honest
  list of the method's limitations (this is **not** a full IDA/Ghidra/BinDiff
  analysis).

## Repository layout

```
reports/            finished Markdown reports (see above)
data/cache/         JSON snapshots of metadata extracted from the binaries
                     (section sizes, source_version, every string by
                     category, heuristic code-block hashes) —
                     *the Apple binaries themselves are not included* in
                     this repo, since they are proprietary firmware and may
                     not be redistributed
tools/              the Python scripts used to compute all of the above
```

## Recomputing from scratch

You need your own copies of `sptm.t8110.release` and `txm.iphoneos.release`
from the matching IPSW/firmware images (they are not provided here and don't
need to be).

```bash
pip install -r tools/requirements.txt

# 1) snapshot a single binary
python3 tools/snapshot.py /path/to/sptm.t8110.release data/cache/sptm_<build>.json
python3 tools/snapshot.py /path/to/txm.iphoneos.release data/cache/txm_<build>.json

# 2) once data/cache/ has snapshots for every version in ORDER
#    (the version list and order live in tools/diffgen.py)
cd tools
python3 diffgen.py sptm
python3 diffgen.py txm
python3 summary.py
```

The `data/cache` and `reports` paths can be overridden with the
`SPTM_CACHE_DIR` and `SPTM_REPORTS_DIR` environment variables.

## What this is, briefly

- **SPTM** is the most privileged monitor in Apple's newer security
  architecture ("exclaves"/Secure Page Table Monitor): it controls physical
  memory and page access rights below the level of the XNU kernel.
- **TXM** is the code-signature verification and trusted-execution monitor
  (Image4/entitlements), layered on top of SPTM.

This is legitimate static reverse engineering of publicly distributed
(IPSW-shipped) system firmware — no disassembly of closed third-party
commercial products, and no key extraction or protection bypass.

## License

The code in `tools/` is MIT (see [`LICENSE`](LICENSE)). The contents of
`reports/` and `data/cache/` are facts recovered by static analysis (names,
strings, sizes, hashes); copyright in Apple's own code naturally remains
with Apple.

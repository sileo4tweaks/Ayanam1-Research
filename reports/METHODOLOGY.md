# Methodology

## What's actually in here

Fifteen builds (`24A5355q`, `24B115`, and so on), each with two binaries:

- `sptm.t8110.release` — the Secure Page Table Monitor. The most privileged
  piece of the stack, sitting below XNU, controlling physical memory and
  page access rights.
- `txm.iphoneos.release` — the Trusted Execution Monitor. Verifies code
  signatures (Image4/entitlements) and enforces trusted execution on top of
  SPTM.

Both are Mach-O arm64e, release builds, **stripped** — the symbol table has
exactly one entry (`__start`). Nothing here was read off a symbol table,
because there isn't one. Everything below is recovered, not looked up.

## Build order

The folder names aren't in order. I sorted them using two things actually
baked into the binaries:

- `LC_SOURCE_VERSION` (XBS source version, `W.X.Y.Z.V`), which climbs
  monotonically for SPTM across the whole set.
- A string TXM carries from its Image4 sub-component:
  `Code Signing Monitor Image4 Module Version 7.0.0: <build date>; root:AppleImage4_txm-<build>~<sub>`
  — it has a literal compile date in it, which settles the order outright.

The iOS version each build maps to (`27.0 beta 1`, `27.2 RC`, etc.) was
checked against public release notes and developer-release listings, not
guessed from the build-number pattern. One wrinkle worth knowing: Apple
skipped iOS 27.1 for every device except iPhone Duo, which is why the chain
jumps straight from `24A` (27.0) to `24B` (27.2) — there's no 27.1 build of
this binary because Apple never shipped one for this hardware.

Four of the fourteen steps turn out to be **byte-for-byte identical files**
(SHA-256 matches exactly) — the monitor wasn't rebuilt in those OS releases
at all:

- `24B115 → 24B119`
- `24B119 → 24B156`
- `24C5049d → 24C5058a`
- `24C5058a → 24C65`
- `24C65 → 24C69`

plus two partial matches where only one of the two binaries changed
(`24B5099f → 24B115`: TXM unchanged; `24C5037i → 24C5049d`: SPTM unchanged).

## Recovering function names without a symbol table

The code is full of `assert()`/`require()`-style macros that embed
`__FUNCTION__`/`__func__` into the panic message, e.g.:

```
"%s: assert '<condition>' failed."
```

At runtime `%s` gets the name of the function that hit the assert, and that
name sits in the binary as its own string, usually right next to the
assert's condition text (the compiler keeps literals from one source file
together). So a name like `sart_assert_power_canary` isn't a guess — it's
the literal identifier from Apple's C source.

What this *can't* do reliably is tell a function name apart from a field or
parameter name that ended up in the same string pool for the same reason
(`region_id`, `addr`, `name` read like logging-macro arguments, not
functions). So the diffs sort identifiers into buckets rather than
pretending they're all functions:

- `identifier_func_or_field` — snake_case, has an underscore. Most of the
  real function names live here (`sart_assert_power_canary`,
  `dart_assert_prop_size`, `assert_ctrr_group_region_unlocked`,
  `hib_sptm_panic_func`, `t8110dart_addr_to_page`...), mixed with some
  struct fields.
- `identifier_enum` — ALL_CAPS constants: violation codes, dispatcher
  commands (`VIOLATION_UAT_INVALID_VADDR`, `SPTM_FUNCTIONID_OUTPUT_AREA`).
- `identifier_other` — short, no underscore, usually a variable.
- `source_file` — paths to `.c`/`.h` files. A changed list here means a
  module was added or dropped. The random XBS temp-dir GUID in these paths
  gets stripped before diffing, otherwise every single build would look like
  it added and removed every file.
- `assert_msg` — the literal C condition text from an assert. If this
  string changed, the check itself changed.
- `panic_or_fmt_msg`, `prose`, `version_marker` — everything else: panic
  text, free-form messages, embedded build/version strings.

## Counting changed code without a symbol table

Beyond strings, there's a rough instruction-level diff:

1. Capstone disassembles the whole `__TEXT_EXEC,__text` section (with
   `skipdata` on, so it doesn't choke on embedded jump tables).
2. Code gets cut into blocks at return instructions (`ret`/`retaa`/`retab`).
   This is not a real function boundary — a tail call (`b other_func`)
   merges two real functions into one block, which is exactly what happens
   around `__start`, where a whole chain of exception handlers shares one
   `ret`. Treat the block count as approximate (500+ for SPTM, 1500+ for
   TXM — right order of magnitude, not exact).
3. Each block is hashed on its mnemonic sequence only — operands, registers,
   and addresses are dropped, so a block that just moved because something
   earlier in the file grew doesn't get flagged as "changed."
4. Hashes from version A and version B are compared as multisets: shared
   hashes are unchanged blocks, the rest are either removed or added.

This can't tell "a function got added" apart from "a function changed by one
instruction" — both look identical (old hash disappears, new one appears).
Actually separating those would need control-flow matching like BinDiff or
Diaphora does, which wasn't attempted here across 28 binary pairs.

One pattern worth flagging: at `24A5424a → 24A437` for SPTM, and especially
TXM (461 of 1516 blocks flagged "changed," zero new or removed
assert/identifier strings), there's a lot of churn with no visible logic
change. Reads like the same source rebuilt through a different
compiler/linker pass — different instruction scheduling, different PAC
layout — not an actual feature change. Treat that step's block-change count
as inflated by rebuild noise, not real edits.

## What this isn't

- No IDA/Ghidra decompilation, no BinDiff/Diaphora-style CFG matching. For
  two binaries across 28 version pairs, that's a multi-week manual project,
  not something one automated pass produces.
- Function names only cover the slice of code that hits an
  assert/require/panic with `__FUNCTION__` in it — a real chunk, not all of
  it.
- Nothing was executed or emulated. This is all static analysis over the
  files in the archive.

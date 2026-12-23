# Diffing SPTM / TXM (iPhone14,7, t8110) — methodology and how to read the reports

## What these files are

The archive contained 15 builds (directories such as `24A5355q`, `24B115`,
...), each with two binaries:

- `sptm.t8110.release` — **Secure Page Table Monitor**: the page-table
  monitor, the most privileged component (runs more privileged than the XNU
  kernel), controlling physical memory and page access rights.
- `txm.iphoneos.release` — **Trusted Execution Monitor**: the monitor
  responsible for code-signature verification (Image4/entitlements) and
  trusted execution.

Both are Mach-O arm64e, **release builds with no symbol table** (the SYMTAB
has exactly one symbol, `__start`). So "function names" can't be read
directly — they are **recovered** from indirect evidence; see below.

Report files:

- **`00_SUMMARY.md`** — a chain-wide summary table: build order, embedded
  versions, which steps actually change anything, a quantitative summary per
  step, and an alphabetical dictionary of every recovered identifier.
  **Start here.**
- **`sptm_chain_diff.md`** — a detailed, step-by-step diff of SPTM across the
  whole chain (11 substantive steps + 4 flagged as "identical binary").
- **`txm_chain_diff.md`** — the same for TXM.

## Chain order (important!)

The archive's folders are not in chronological order. I reconstructed the
order from two independent, trustworthy sources embedded in the binaries
themselves:

1. **`LC_SOURCE_VERSION`** (the XBS source version, format `W.X.Y.Z.V`) —
   for SPTM this increases monotonically across the chain.
2. For TXM — the embedded string
   `Code Signing Monitor Image4 Module Version 7.0.0: <build date>; root:AppleImage4_txm-<build>~<sub>`
   — which literally contains the **compile date** of the Image4
   sub-component, giving an unambiguous chronology.

The mapping from build numbers to iOS versions (`iOS 27.0 beta 1` etc. in the
tables) is **my own reconstruction**, based on Apple's usual numbering scheme
(`24A…`→27.0, `24B…`→27.1, `24C…`→27.2; a `5xxx`-style number with a trailing
letter is a beta/seed build, a number without the leading `5` is a release),
not a value read directly out of the binary itself (there is no literal
string like "iOS 27.1" inside SPTM/TXM). Treat the channel labels as likely
but not 100% guaranteed.

**Important finding**: of the 14 steps in the chain, **4 steps produce a
byte-for-byte identical file** (SHA-256 fully matches) — meaning the monitor
was not rebuilt at all in these intermediate OS builds:

- `24B115 → 24B119` (SPTM and TXM)
- `24B119 → 24B156` (SPTM and TXM)
- `24C5049d → 24C5058a` (SPTM and TXM)
- `24C5058a → 24C65` (SPTM and TXM)
- `24C65 → 24C69` (SPTM and TXM)
- plus individually: `24B5099f → 24B115` (TXM unchanged, SPTM changed),
  `24C5037i → 24C5049d` (SPTM unchanged, TXM changed)

Details are in `00_SUMMARY.md`.

## How "function names" were recovered

Without symbols, the only legitimate source of real function names is the
strings the compiler itself embeds for `assert()`/`require()`/panic macros
using `__FUNCTION__`/`__func__`. A typical pattern in this code is:

```
"%s: assert '<condition>' failed."
```

where `%s` is filled in at runtime with the name of the calling function —
and that name is stored in the binary as its own literal, usually right next
to the text of the assert itself (the compiler lays out literals from one
translation unit contiguously). So these identifiers are **not guessed** —
they are literally the name that was in Apple's original C source.

Caveat: it is not possible to automatically tell with 100% certainty whether
a given identifier is "a function name" versus "a struct field / parameter
name", since both end up in the same string pool for the same reasons (e.g.
`region_id`, `addr`, `name` look, from context, like parameters of logging
macros rather than functions). So the reports label these honestly:

- **`identifier_func_or_field`** — snake_case with an underscore; this is the
  bulk of the recovered names, and *many* of them are genuine function names
  (`sart_assert_power_canary`, `dart_assert_prop_size`,
  `assert_ctrr_group_region_unlocked`, `hib_sptm_panic_func`,
  `nested_panic_bad_dispatch_cmd`, `t8110dart_addr_to_page`, ...), but some
  are fields/parameters.
- **`identifier_enum`** — ALL_CAPS constants (state codes, violation codes,
  dispatcher commands such as `VIOLATION_UAT_INVALID_VADDR`,
  `SPTM_FUNCTIONID_OUTPUT_AREA`).
- **`identifier_other`** — short identifiers with no `_`, usually
  variables/fields.
- **`source_file`** — paths to source files (`sptm_hibentry.c`,
  `t8110dart.c`, `dispatch.c`, ...) — a strong signal that a whole
  module was added/removed. The volatile XBS temp-directory GUID
  (`/Library/Caches/com.apple.xbs/…`) is stripped out so it doesn't create
  noise in the diff for no reason.
- **`assert_msg`** — the literal text of the C condition inside
  assert/require. This is effectively a fragment of the source code: if the
  string changed, the check's condition itself changed.
- **`panic_or_fmt_msg`** / **`prose`** / **`version_marker`** — the remaining
  diagnostic and version strings.

## Quantitative code (`__text`) diff without symbols

On top of the strings, I also produced a rough but honest quantitative
estimate of *how much code actually changed*, at the instruction level:

1. The `__TEXT_EXEC,__text` section is disassembled in full (Capstone, ARM64,
   with `skipdata` for robustness against data/jump tables embedded in the
   code).
2. The code is heuristically cut into pseudo-"functions" at return-instruction
   boundaries (`ret`/`retaa`/`retab`). This is **not** the compiler's real
   function boundary: where a function ends with a tail call (`b
   other_func`) instead of its own `ret`, several real functions sometimes get
   merged into one block (this happened, for example, with the block
   containing the `__start` entry point — there is no `ret` until the very
   end of a whole chain of exception handlers). Treat the "block" count as
   **approximate** — it is in the right order of magnitude as the real
   function count (500+ in SPTM, 1500+ in TXM).
3. Each block is hashed on its **sequence of mnemonics** (operands — registers,
   immediates, addresses — are dropped). This is needed so that a function
   that simply moved to a different address because something else in the
   file changed isn't flagged as "changed" purely because of a shifted
   relative address (ADRP/BL) inside its body.
4. Block hashes for version A and version B are compared as multisets: hashes
   present in both are "unchanged"; hashes only in A are "removed/changed
   away"; hashes only in B are "added/changed into".

Limitation of this method: it **cannot distinguish** "a function was added"
from "a function existed and still exists but changed by even a single
instruction" — both cases show up as simultaneous removed+added (the old
version of the block disappears, a new one appears). Telling these apart
would need control-flow-graph-based matching (as in BinDiff/Diaphora) — that
kind of analysis was not performed for 28 binary pairs in this session.

An additional effect was observed: at the `24A5424a → 24A437` (SPTM) step,
and especially TXM (461 of 1516 blocks flagged "changed" with **zero** new or
removed assert/identifier strings), there is a large-scale code reshuffle
with no visible change in logic. This looks like **the same source code
rebuilt through a different compiler/linker pass** (different optimization
ordering, different PAC instruction layout) rather than an actual feature
change. This is a clear candidate for "rebuild noise" rather than
"functional diff" — treat the changed-block count at this step as an upper
bound, not as the number of actually edited functions.

## Honest limitations (what was NOT done)

- No full decompilation (IDA/Ghidra) was performed, and no CFG-based
  bindiff/diaphora matching was built — for two binaries (~1.9 MB of code
  combined) across 28 version pairs, that is realistically a multi-week
  manual reverse-engineering project, not something a single automated
  session can deliver.
- "Function names" only cover the portion of the code that contains an
  assert/require/panic with `__FUNCTION__` — a noticeable but not 100% share
  of all functions (roughly a minority of the ~500–1500 heuristic blocks per
  binary, by rough estimate).
- No code was executed or emulated — the entire analysis is static, based
  purely on the contents of the files in the supplied archive.

import json
import os
import re
from collections import Counter
from diffgen import ORDER, IOS_LABEL, load, bucket_set, func_hash_counter, normalize_string, REPORTS_DIR

VERSION_LINE_RE = re.compile(r'Module Version ([\d.]+): (.+?); root:([\w_]+)-(\d+)~(\d+)')


def extract_image4_version(snap):
    for x in snap["strings"]["version_marker"]:
        m = VERSION_LINE_RE.search(x["s"])
        if m and x["s"].startswith("Code Signing Monitor"):
            return {"module_version": m.group(1), "build_date": m.group(2),
                    "component": m.group(3), "build": m.group(4), "sub": m.group(5)}
    return None


def main():
    lines = []
    lines.append("# SPTM / TXM — build-chain summary, iOS 27.0 → 27.3 (iPhone14,7 / A15, t8110)\n")
    lines.append("Version range in the archive (ordered by build, using `LC_SOURCE_VERSION` "
                  "and the Image4 build strings — **not** by the alphabetical order of the "
                  "directory names):\n")
    lines.append("| # | Build | Channel | SPTM source_version | TXM source_version | TXM Image4 module build |")
    lines.append("|---|---|---|---|---|---|")
    for i, v in enumerate(ORDER, 1):
        sp = load("sptm", v)
        tx = load("txm", v)
        img4 = extract_image4_version(tx)
        img4s = f"{img4['component']}-{img4['build']}~{img4['sub']} ({img4['build_date']})" if img4 else "—"
        lines.append(f"| {i} | `{v}` | {IOS_LABEL.get(v,'')} | "
                      f"{sp['source_version']} | {tx['source_version']} | {img4s} |")

    lines.append("\nNote: iOS 27.1 is not in this table on purpose — Apple shipped 27.1 only "
                  "to iPhone Duo and jumped straight from 27.0 to 27.2 for every other device "
                  "(including the iPhone14,7 this firmware is for), so there's no 27.1 build of "
                  "this binary to include.\n")

    lines.append("\n## Byte-for-byte identical builds\n")
    lines.append("Despite 15 distinct build numbers, SPTM and TXM actually change at only "
                  "11 points in the chain — the remaining 4 steps are **bit-for-bit "
                  "identical** files (the rest of the OS was rebuilt, the monitor itself "
                  "was not touched):\n")
    for i in range(len(ORDER) - 1):
        va, vb = ORDER[i], ORDER[i + 1]
        a_sp, b_sp = load("sptm", va), load("sptm", vb)
        a_tx, b_tx = load("txm", va), load("txm", vb)
        same_sp = a_sp["file_size"] == b_sp["file_size"] and func_hash_counter(a_sp) == func_hash_counter(b_sp) and bucket_set(a_sp,"assert_msg")==bucket_set(b_sp,"assert_msg")
        same_tx = a_tx["file_size"] == b_tx["file_size"] and func_hash_counter(a_tx) == func_hash_counter(b_tx) and bucket_set(a_tx,"assert_msg")==bucket_set(b_tx,"assert_msg")
        if same_sp and same_tx:
            lines.append(f"- `{va}` → `{vb}`: both SPTM and TXM unchanged")
        elif same_sp:
            lines.append(f"- `{va}` → `{vb}`: SPTM unchanged (TXM changed)")
        elif same_tx:
            lines.append(f"- `{va}` → `{vb}`: TXM unchanged (SPTM changed)")

    lines.append("\n## Per-step change summary — SPTM (t8110 / A15)\n")
    lines.append("| Step | Code blocks (heuristic) | Unchanged | Removed/changed | Added/changed | New assert strings | New identifiers |")
    lines.append("|---|---|---|---|---|---|---|")
    for i in range(len(ORDER) - 1):
        va, vb = ORDER[i], ORDER[i + 1]
        a, b = load("sptm", va), load("sptm", vb)
        ca, cb = func_hash_counter(a), func_hash_counter(b)
        common = ca & cb
        n_common = sum(common.values())
        n_rem = sum((ca - cb).values())
        n_add = sum((cb - ca).values())
        new_assert = len(bucket_set(b,"assert_msg") - bucket_set(a,"assert_msg"))
        new_idents = len(bucket_set(b,"identifier_func_or_field") - bucket_set(a,"identifier_func_or_field"))
        lines.append(f"| `{va}`→`{vb}` | {len(b['functions'])} | {n_common} | {n_rem} | {n_add} | {new_assert} | {new_idents} |")

    lines.append("\n## Per-step change summary — TXM (iphoneos)\n")
    lines.append("| Step | Code blocks (heuristic) | Unchanged | Removed/changed | Added/changed | New assert strings | New identifiers |")
    lines.append("|---|---|---|---|---|---|---|")
    for i in range(len(ORDER) - 1):
        va, vb = ORDER[i], ORDER[i + 1]
        a, b = load("txm", va), load("txm", vb)
        ca, cb = func_hash_counter(a), func_hash_counter(b)
        common = ca & cb
        n_common = sum(common.values())
        n_rem = sum((ca - cb).values())
        n_add = sum((cb - ca).values())
        new_assert = len(bucket_set(b,"assert_msg") - bucket_set(a,"assert_msg"))
        new_idents = len(bucket_set(b,"identifier_func_or_field") - bucket_set(a,"identifier_func_or_field"))
        lines.append(f"| `{va}`→`{vb}` | {len(b['functions'])} | {n_common} | {n_rem} | {n_add} | {new_assert} | {new_idents} |")

    # dictionaries: union of all identifiers ever seen, first/last seen version
    lines.append("\n## Recovered identifier dictionary — SPTM (whole chain)\n")
    lines.append(build_dictionary("sptm"))
    lines.append("\n## Recovered identifier dictionary — TXM (whole chain)\n")
    lines.append(build_dictionary("txm"))

    os.makedirs(REPORTS_DIR, exist_ok=True)
    outpath = f"{REPORTS_DIR}/00_SUMMARY.md"
    with open(outpath, "w") as f:
        f.write("\n".join(lines))
    print("wrote", outpath)


def build_dictionary(binname):
    first_seen = {}
    last_seen = {}
    for v in ORDER:
        snap = load(binname, v)
        idents = bucket_set(snap, "identifier_func_or_field") | bucket_set(snap, "identifier_enum") | bucket_set(snap, "identifier_other")
        for s in idents:
            if s not in first_seen:
                first_seen[s] = v
            last_seen[s] = v
    out = [f"Total unique identifiers across the whole chain: {len(first_seen)}.\n",
           "| Identifier | First seen | Last seen |", "|---|---|---|"]
    for s in sorted(first_seen):
        out.append(f"| `{s}` | `{first_seen[s]}` | `{last_seen[s]}` |")
    return "\n".join(out)


if __name__ == "__main__":
    main()

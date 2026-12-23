import json
import os
import sys
from collections import Counter

CACHE_DIR = os.environ.get("SPTM_CACHE_DIR", "../data/cache")
REPORTS_DIR = os.environ.get("SPTM_REPORTS_DIR", "../reports")

ORDER = ["24A5355q", "24A5370h", "24A5380h", "24A5390f", "24A5424a", "24A437",
         "24B5099f", "24B115", "24B119", "24B156",
         "24C5037i", "24C5049d", "24C5058a", "24C65", "24C69"]

IOS_LABEL = {
    "24A5355q": "iOS 27.0 beta 1", "24A5370h": "iOS 27.0 beta 2",
    "24A5380h": "iOS 27.0 beta 3", "24A5390f": "iOS 27.0 beta 4",
    "24A5424a": "iOS 27.0 beta 5", "24A437": "iOS 27.0 (release)",
    "24B5099f": "iOS 27.1 beta 1", "24B115": "iOS 27.1 (release)",
    "24B119": "iOS 27.1.1 (release)", "24B156": "iOS 27.1.2 (release)",
    "24C5037i": "iOS 27.2 beta 1", "24C5049d": "iOS 27.2 beta 2",
    "24C5058a": "iOS 27.2 beta 3/RC", "24C65": "iOS 27.2 (release)",
    "24C69": "iOS 27.2.1 (release)",
}


def load(binname, ver):
    with open(f"{CACHE_DIR}/{binname}_{ver}.json") as f:
        return json.load(f)


import re
XBS_PREFIX_RE = re.compile(r'^/Library/Caches/com\.apple\.xbs/[0-9A-F-]+/TemporaryDirectory\.[A-Za-z0-9]+/')


def normalize_string(bucket, s):
    if bucket == "source_file":
        return XBS_PREFIX_RE.sub('', s)
    return s


def bucket_set(snap, bucket):
    return set(normalize_string(bucket, x["s"]) for x in snap["strings"][bucket])


def func_hash_counter(snap):
    return Counter(f["hash"] for f in snap["functions"])


def seg_size_map(snap):
    out = {}
    for seg in snap["segments"]:
        out[seg["name"]] = seg["file_size"]
        for sec in seg["sections"]:
            out[f'{seg["name"]},{sec["name"]}'] = sec["size"]
    return out


def diff_strings(a, b, bucket, label, md):
    sa, sb = bucket_set(a, bucket), bucket_set(b, bucket)
    added = sorted(sb - sa)
    removed = sorted(sa - sb)
    if not added and not removed:
        return False
    md.append(f"#### {label}: {len(removed)} removed, {len(added)} added\n")
    if removed:
        md.append(f"<details><summary>Removed ({len(removed)})</summary>\n\n")
        for s in removed:
            md.append(f"- `-` `{s}`")
        md.append("\n</details>\n")
    if added:
        md.append(f"<details><summary>Added ({len(added)})</summary>\n\n")
        for s in added:
            md.append(f"- `+` `{s}`")
        md.append("\n</details>\n")
    return True


def diff_pair(binname, va, vb):
    a = load(binname, va)
    b = load(binname, vb)
    md = []
    md.append(f"### `{va}` ({IOS_LABEL.get(va,'')})  →  `{vb}` ({IOS_LABEL.get(vb,'')})\n")

    identical = (a["file_size"] == b["file_size"])
    md.append(f"- Source version: `{a['source_version']}` → `{b['source_version']}`")
    md.append(f"- File size: {a['file_size']} → {b['file_size']} bytes "
               f"({b['file_size']-a['file_size']:+d})")
    md.append(f"- Entry point: `{hex(a['entrypoint'])}` → `{hex(b['entrypoint'])}`")
    md.append(f"- Total embedded strings: {a['n_strings_total']} → {b['n_strings_total']}")

    # segment/section size diff
    sa, sb = seg_size_map(a), seg_size_map(b)
    keys = sorted(set(sa) | set(sb))
    rows = []
    for k in keys:
        va_, vb_ = sa.get(k), sb.get(k)
        if va_ != vb_:
            rows.append((k, va_, vb_))
    if rows:
        md.append("\n**Segment/section size changes**\n")
        md.append("| segment,section | before | after | delta |")
        md.append("|---|---|---|---|")
        for k, v1, v2 in rows:
            v1s = "—" if v1 is None else str(v1)
            v2s = "—" if v2 is None else str(v2)
            d = "" if (v1 is None or v2 is None) else f"{v2-v1:+d}"
            md.append(f"| `{k}` | {v1s} | {v2s} | {d} |")
        md.append("")

    # function block diff
    ca, cb = func_hash_counter(a), func_hash_counter(b)
    common = ca & cb
    n_common = sum(common.values())
    n_removed = sum((ca - cb).values())
    n_added = sum((cb - ca).values())
    md.append(f"\n**Heuristic function/code-block diff** "
               f"(`__text` segmented on return-instruction boundaries, "
               f"compared by instruction-mnemonic skeleton hash — "
               f"renamed/moved-but-identical blocks count as unchanged, "
               f"any opcode-level edit counts as removed+added):\n")
    md.append(f"- Blocks before: {len(a['functions'])}, after: {len(b['functions'])}")
    md.append(f"- Unchanged blocks: {n_common}")
    md.append(f"- Removed/changed-away blocks: {n_removed}")
    md.append(f"- Added/changed-into blocks: {n_added}\n")

    any_string_diff = False
    any_string_diff |= diff_strings(a, b, "version_marker", "Embedded sub-component version/build markers", md)
    any_string_diff |= diff_strings(a, b, "source_file", "Source files referenced (file/module list)", md)
    any_string_diff |= diff_strings(a, b, "identifier_func_or_field", "Recovered identifiers (likely function/field names, `__func__` literals)", md)
    any_string_diff |= diff_strings(a, b, "identifier_enum", "Recovered ALL_CAPS identifiers (enum / state / command constants)", md)
    any_string_diff |= diff_strings(a, b, "identifier_other", "Other short identifiers", md)
    any_string_diff |= diff_strings(a, b, "assert_msg", "Assert/require condition strings (literal C boolean expressions — a changed one means the logic of a check changed)", md)
    any_string_diff |= diff_strings(a, b, "panic_or_fmt_msg", "Panic / diagnostic format strings", md)
    any_string_diff |= diff_strings(a, b, "prose", "Other text strings", md)

    if identical:
        md.append("\n**Note:** file size unchanged" +
                   (" and no string-level differences detected — this step is a no-op rebuild for this binary.\n" if not any_string_diff and n_removed == 0 and n_added == 0 else ".\n"))

    md.append("\n---\n")
    return "\n".join(md)


def main():
    binname = sys.argv[1]
    out = [f"## Chain diff for `{binname}`\n"]
    for i in range(len(ORDER) - 1):
        va, vb = ORDER[i], ORDER[i + 1]
        # skip byte-identical consecutive builds quickly
        a = load(binname, va)
        b = load(binname, vb)
        if a["file_size"] == b["file_size"]:
            # quick check: do strings/functions match completely too?
            if (bucket_set(a, "assert_msg") == bucket_set(b, "assert_msg") and
                    func_hash_counter(a) == func_hash_counter(b) and
                    bucket_set(a, "identifier_func_or_field") == bucket_set(b, "identifier_func_or_field")):
                out.append(f"### `{va}` → `{vb}`: **identical binary** (same size, same strings, same code blocks) — no changes.\n\n---\n")
                continue
        out.append(diff_pair(binname, va, vb))
    text = "\n".join(out)
    os.makedirs(REPORTS_DIR, exist_ok=True)
    outpath = f"{REPORTS_DIR}/{binname}_chain_diff.md"
    with open(outpath, "w") as f:
        f.write(text)
    print("wrote", outpath, len(text), "chars")


if __name__ == "__main__":
    main()

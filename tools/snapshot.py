"""
Build a cached JSON snapshot of everything we can statically recover from
one SPTM or TXM Mach-O image: segment/section sizes, LC_SOURCE_VERSION,
every embedded string, and a heuristic function/skeleton-hash table.

Usage: python3 -I snapshot.py <path-to-binary> <out.json>
"""
import sys
import json
import re
import hashlib
import lief
import capstone as cs

IDENT_RE = re.compile(r'^[A-Za-z_][A-Za-z0-9_]{2,63}$')
RET_MNEMONICS = {"ret", "retaa", "retab", "eret", "eretaa", "eretab"}


def get_text_section(binary):
    for seg in binary.segments:
        if seg.name == "__TEXT_EXEC":
            for sec in seg.sections:
                if sec.name == "__text":
                    return sec
    for seg in binary.segments:
        if seg.name == "__TEXT":
            for sec in seg.sections:
                if sec.name == "__text":
                    return sec
    raise RuntimeError("no __text section")


def get_cstring_section(binary):
    for seg in binary.segments:
        for sec in seg.sections:
            if sec.name == "__cstring":
                return sec
    return None


def extract_strings(binary):
    sec = get_cstring_section(binary)
    if sec is None:
        return []
    data = bytes(sec.content)
    base = sec.virtual_address
    out = []
    start = 0
    for i, byte in enumerate(data):
        if byte == 0:
            if i > start:
                raw = data[start:i]
                try:
                    txt = raw.decode("utf-8")
                except UnicodeDecodeError:
                    txt = None
                if txt is not None:
                    out.append((base + start, txt))
            start = i + 1
    return out


VERSION_MARKER_RE = re.compile(
    r'^@\(#\)VERSION|RELEASE_ARM64E|_Guarded-\d+$|^[A-Za-z0-9_.]+-\d+~\d+/'
)


def classify_string(s):
    """Return one of: source_file, assert_msg, identifier_func, identifier_enum,
    identifier_other, version_marker, prose."""
    if VERSION_MARKER_RE.search(s):
        return "version_marker"
    if re.search(r'\.(c|cpp|cc|h|hpp)$', s):
        return "source_file"
    if IDENT_RE.match(s):
        if s.isupper():
            return "identifier_enum"
        # heuristica: function-like names tend to have a verb-ish or
        # subsystem prefix and at least one underscore; plain short
        # lowercase tokens with no underscore are usually field/var names.
        if "_" in s and not s.isupper():
            return "identifier_func_or_field"
        return "identifier_other"
    if "assert" in s.lower() and ("failed" in s.lower() or s.startswith("%s: assert")):
        return "assert_msg"
    if s.startswith("%s") or "panic" in s.lower() or "PANIC" in s:
        return "panic_or_fmt_msg"
    return "prose"


def source_version(binary):
    for c in binary.commands:
        s = str(c)
        if "SOURCE_VERSION" in s:
            m = re.search(r'Version:\s*([0-9.]+)', s)
            if m:
                return m.group(1)
    return None


def segment_layout(binary):
    out = []
    for seg in binary.segments:
        secs = []
        for sec in seg.sections:
            secs.append({"name": sec.name, "vaddr": int(sec.virtual_address),
                          "size": int(sec.size)})
        out.append({"name": seg.name, "vaddr": int(seg.virtual_address),
                     "vsize": int(seg.virtual_size),
                     "file_offset": int(seg.file_offset),
                     "file_size": int(seg.file_size),
                     "sections": secs})
    return out


def disasm_function_blocks(binary):
    sec = get_text_section(binary)
    code = bytes(sec.content)
    base = sec.virtual_address

    md = cs.Cs(cs.CS_ARCH_ARM64, cs.CS_MODE_ARM)
    md.detail = False
    md.skipdata = True
    md.skipdata_setup = (".byte", None, None)

    insns = list(md.disasm(code, base))
    blocks = []
    cur = 0
    n = len(insns)
    for i in range(n):
        if insns[i].mnemonic in RET_MNEMONICS:
            blocks.append((cur, i))
            cur = i + 1
    if cur < n:
        blocks.append((cur, n - 1))

    out = []
    for (s_idx, e_idx) in blocks:
        if s_idx > e_idx:
            continue
        start = insns[s_idx].address
        end = insns[e_idx].address + insns[e_idx].size
        skeleton = "|".join(ins.mnemonic for ins in insns[s_idx:e_idx + 1])
        h = hashlib.sha256(skeleton.encode()).hexdigest()
        out.append({"start": int(start), "end": int(end),
                     "n_insn": e_idx - s_idx + 1, "hash": h})
    return out


def main():
    path, outpath = sys.argv[1], sys.argv[2]
    b = lief.parse(path)
    if b is None:
        raise RuntimeError("parse failed: " + path)

    strs = extract_strings(b)
    buckets = {"source_file": [], "assert_msg": [], "panic_or_fmt_msg": [],
               "identifier_enum": [], "identifier_func_or_field": [],
               "identifier_other": [], "version_marker": [], "prose": []}
    for vaddr, s in strs:
        buckets[classify_string(s)].append({"vaddr": int(vaddr), "s": s})

    functions = disasm_function_blocks(b)

    snap = {
        "path": path,
        "file_size": None,
        "source_version": source_version(b),
        "entrypoint": int(b.entrypoint),
        "segments": segment_layout(b),
        "n_strings_total": len(strs),
        "strings": buckets,
        "functions": functions,
    }
    import os
    snap["file_size"] = os.path.getsize(path)

    with open(outpath, "w") as f:
        json.dump(snap, f)
    print("OK", outpath, "strings=", len(strs), "functions=", len(functions))


if __name__ == "__main__":
    main()

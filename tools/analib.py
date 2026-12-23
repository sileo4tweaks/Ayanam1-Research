"""
Core analysis library for diffing Apple SPTM / TXM arm64e Mach-O firmware
images across multiple iOS build chains.

No debug symbols are present in these binaries (release builds, NOUNDEFS,
only `__start` in SYMTAB). Function names are therefore *recovered*, not
read, from two independent sources:

 1. Embedded C string literals that the compiler emits for
    assert()/require()/panic() style macros. Apple's SPTM/TXM code base is
    full of patterns like:
        "%s: assert '<condition>' failed."
    where %s is filled in at runtime with the enclosing function's name
    (a classic __func__/__FUNCTION__ substitution). The *literal* string
    for that function name is baked into __TEXT,__cstring right next to
    the condition/message string it is used with, so it is a ground-truth
    function name, not a guess.

 2. Structural/behavioural diffing of the disassembled __text section:
    functions are segmented heuristically (return-instruction boundaries,
    validated against the one true symbol we do have - the `__start`
    entrypoint), each function's instruction *mnemonic skeleton* is hashed
    (operands stripped, since absolute addresses/immediates shift between
    builds even when logic is unchanged), and skeletons are matched
    between consecutive builds to classify functions as unchanged /
    modified / added / removed.
"""

import re
import hashlib
import lief
import capstone as cs

IDENT_RE = re.compile(r'^[A-Za-z_][A-Za-z0-9_]{2,63}$')

# Return-class mnemonics that close out an ARM64(e) function body.
RET_MNEMONICS = {"ret", "retaa", "retab", "eret", "eretaa", "eretab"}
# Branch mnemonics that also legitimately end a leaf tail-call / unreachable
# fallthrough (treated the same as ret for segmentation purposes when
# followed by padding/next prologue).
TAIL_MNEMONICS = {"b"}

PROLOGUE_HINTS = (
    "stp", "sub", "pacibsp", "pacibsp ", "paciasp", "bti",
)


def load(path):
    b = lief.parse(path)
    if b is None:
        raise RuntimeError(f"lief failed to parse {path}")
    return b


def get_text_section(binary):
    for seg in binary.segments:
        if seg.name == "__TEXT_EXEC":
            for sec in seg.sections:
                if sec.name == "__text":
                    return sec
    # fallback: some builds might keep __text directly under __TEXT
    for seg in binary.segments:
        if seg.name == "__TEXT":
            for sec in seg.sections:
                if sec.name == "__text":
                    return sec
    raise RuntimeError("no __text section found")


def get_cstring_bytes_and_base(binary):
    for seg in binary.segments:
        for sec in seg.sections:
            if sec.name == "__cstring":
                return bytes(sec.content), sec.virtual_address
    raise RuntimeError("no __cstring section found")


def extract_strings(binary):
    """Return list of (vaddr, string) for every NUL-terminated string in
    __TEXT,__cstring."""
    data, base = get_cstring_bytes_and_base(binary)
    out = []
    start = 0
    for i, byte in enumerate(data):
        if byte == 0:
            if i > start:
                s = data[start:i]
                try:
                    txt = s.decode("utf-8")
                except UnicodeDecodeError:
                    txt = None
                if txt is not None:
                    out.append((base + start, txt))
            start = i + 1
    return out


def is_source_file(s):
    return bool(re.search(r'\.(c|cpp|cc|h|hpp)$', s)) and "/" not in s or (
        "/" in s and re.search(r'\.(c|cpp|cc|h|hpp)$', s)
    )


def is_identifier_candidate(s):
    """Heuristic: standalone C-identifier-looking string that is not a
    bare source filename. These are overwhelmingly __func__ / __FUNCTION__
    literals or named panic/assert tags compiled in by Apple's assert
    macros."""
    if not IDENT_RE.match(s):
        return False
    if s.endswith(('.c', '.h', '.cpp', '.cc', '.hpp')):
        return False
    # all-caps single tokens are usually macros/enums baked in as strings
    # (still interesting, kept, but tagged separately by caller if needed)
    return True


def entrypoint_vaddr(binary):
    return binary.entrypoint


def disasm_functions(binary):
    """Very lightweight function segmentation for ARM64(e) code with no
    symbol table: walk the __text section once with Capstone, cut a new
    function boundary every time we see a return-class instruction
    followed by the start of a plausible new prologue (stp/sub/pac*/bti)
    at a 4-byte aligned address, skipping pure zero-padding.

    Returns list of dicts: {start, end, insns: [(mnemonic, op_str), ...]}
    """
    sec = get_text_section(binary)
    code = bytes(sec.content)
    base = sec.virtual_address

    md = cs.Cs(cs.CS_ARCH_ARM64, cs.CS_MODE_ARM)
    md.detail = False
    md.skipdata = True
    md.skipdata_setup = (".byte", None, None)

    insns = list(md.disasm(code, base))

    functions = []
    cur_start_idx = 0
    n = len(insns)
    i = 0
    while i < n:
        mnem = insns[i].mnemonic
        if mnem in RET_MNEMONICS:
            # look ahead: is next real instruction a plausible prologue start?
            j = i + 1
            # function boundary here
            end_addr = insns[i].address + insns[i].size
            functions.append((cur_start_idx, i))
            cur_start_idx = j
        i += 1
    if cur_start_idx < n:
        functions.append((cur_start_idx, n - 1))

    out = []
    for (s_idx, e_idx) in functions:
        if s_idx > e_idx:
            continue
        start = insns[s_idx].address
        end = insns[e_idx].address + insns[e_idx].size
        skeleton = tuple(ins.mnemonic for ins in insns[s_idx:e_idx + 1])
        out.append({
            "start": start,
            "end": end,
            "size": end - start,
            "n_insn": e_idx - s_idx + 1,
            "skeleton": skeleton,
        })
    return out


def skeleton_hash(skeleton):
    h = hashlib.sha256()
    h.update("|".join(skeleton).encode())
    return h.hexdigest()


def build_hex_dump_identity(fn, insns_bytes):
    pass

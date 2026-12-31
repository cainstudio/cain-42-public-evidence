"""Everything that touches untrusted input. Nothing here executes, imports or unpickles submitted content."""
import csv, hashlib, io, json, os, re, stat, tarfile, unicodedata, zipfile
from pathlib import Path
MAX_FILES, MAX_FILE, MAX_TOTAL, MAX_RATIO, MAX_PATH, MAX_DEPTH, MAX_JSON, MAX_ROWS = 5000, 200 * 2 ** 20, 500 * 2 ** 20, 200, 240, 12, 20 * 2 ** 20, 200_000
class Unsafe(Exception): "the package must not be opened further"
class Malformed(Exception): "a file cannot be read as what it should be"
sha = lambda b: hashlib.sha256(b).hexdigest()
def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def canon(x): return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False).encode()

def check_name(n):
    if not n or len(n) > MAX_PATH or n.startswith("/") or "\\" in n or re.search(r"[\x00-\x1f\x7f]", n) or re.match(r"[A-Za-z]:", n): raise Unsafe(f"path not allowed: {n[:80]!r}")
    parts = n.rstrip("/").split("/")
    if len(parts) > MAX_DEPTH or any(p in ("", ".", "..") for p in parts): raise Unsafe(f"path not allowed: {n[:80]!r}")
    return "/".join(parts)

class _Out:
    def __init__(self, dest): self.dest, self.seen, self.total, self.n = Path(dest), set(), 0, 0
    def put(self, name, stream, declared, packed=None):
        name = check_name(name); key = unicodedata.normalize("NFC", name).casefold(); self.n += 1
        if key in self.seen: raise Unsafe(f"two files with the same name: {name!r}")
        self.seen.add(key)
        if self.n > MAX_FILES: raise Unsafe("too many files")
        if declared > MAX_FILE or (packed is not None and declared > 2 ** 20 and declared > MAX_RATIO * max(1, packed)): raise Unsafe(f"file too large or packed too tightly: {name!r}")
        p = self.dest / name; p.parent.mkdir(parents=True, exist_ok=True); size = 0
        fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0), 0o600)
        with os.fdopen(fd, "wb") as f:
            for b in iter(lambda: stream.read(1 << 16), b""):
                size += len(b); self.total += len(b)
                if size > MAX_FILE or self.total > MAX_TOTAL: raise Unsafe("package too large")
                f.write(b)

def unpack(src, dest):
    """Copies a directory, zip or tar into the empty folder dest. Links, devices and paths that leave the folder are refused, not repaired."""
    src, out = Path(src), _Out(dest)
    if src.is_symlink(): raise Unsafe("the package itself is a link")
    if src.is_dir():
        for d, ds, fs in os.walk(src, followlinks=False):
            ds.sort()
            for n in sorted(ds + fs):
                p = Path(d) / n; m = os.lstat(p).st_mode
                if stat.S_ISDIR(m): continue
                if not stat.S_ISREG(m): raise Unsafe(f"not a plain file: {str(p.relative_to(src))!r}")
                with open(p, "rb") as f: out.put(p.relative_to(src).as_posix(), f, os.lstat(p).st_size)
        return
    if src.stat().st_size > MAX_TOTAL: raise Unsafe("package too large")
    try:
        if zipfile.is_zipfile(src):
            with zipfile.ZipFile(src) as z:
                for i in z.infolist():
                    mode = i.external_attr >> 16
                    if i.is_dir(): check_name(i.filename); continue
                    if i.flag_bits & 1: raise Unsafe("encrypted file")
                    if mode and stat.S_IFMT(mode) not in (0, stat.S_IFREG): raise Unsafe(f"not a plain file: {i.filename!r}")
                    with z.open(i) as f: out.put(i.filename, f, i.file_size, i.compress_size)
        elif tarfile.is_tarfile(src):
            budget = 0
            with tarfile.open(src, "r:*") as t:
                for i in t:
                    budget += 1
                    if budget > 2 * MAX_FILES: raise Unsafe("too many files")
                    name = i.name[2:] if i.name.startswith("./") else i.name
                    if i.isdir():
                        if name not in ("", "."): check_name(name)
                        continue
                    if not i.isreg(): raise Unsafe(f"not a plain file: {i.name[:80]!r}")
                    out.put(name, t.extractfile(i), i.size)
        else: raise Unsafe("neither a folder, a zip nor a tar file")
    except (zipfile.BadZipFile, tarfile.TarError, EOFError, OSError, RuntimeError, NotImplementedError, ValueError, __import__("zlib").error, __import__("lzma").LZMAError) as e: raise Unsafe(f"damaged archive: {type(e).__name__}")

def _pairs(p):
    d = {}
    for k, v in p:
        if k in d: raise Malformed(f"key given twice: {k[:60]!r}")
        d[k] = v
    return d
def _bad(x): raise Malformed(f"not a number: {x}")
def loads(b, what="JSON"):
    if len(b) > MAX_JSON: raise Malformed(f"{what}: too large")
    try: return json.loads(b.decode("utf-8"), object_pairs_hook=_pairs, parse_constant=_bad)
    except (ValueError, RecursionError) as e: raise Malformed(f"{what}: {type(e).__name__}")
def load_json(p):
    try: x = loads(Path(p).read_bytes(), Path(p).name)
    except OSError as e: raise Malformed(f"{Path(p).name}: {type(e).__name__}")
    if not isinstance(x, dict): raise Malformed(f"{Path(p).name}: not an object")
    return x
def load_lines(p):
    b = Path(p).read_bytes()
    if len(b) > MAX_JSON: raise Malformed(f"{Path(p).name}: too large")
    rows = [loads(l, f"{Path(p).name} line {i}") for i, l in enumerate(b.split(b"\n"), 1) if l.strip()]
    if len(rows) > MAX_ROWS or not all(isinstance(r, dict) for r in rows): raise Malformed(f"{Path(p).name}: not a list of objects")
    return rows
def load_csv(p, columns):
    b = Path(p).read_bytes()
    if len(b) > MAX_JSON: raise Malformed("results.csv: too large")
    try:
        r = csv.reader(io.StringIO(b.decode("utf-8"), newline="")); head = next(r, None)
        if head != list(columns): raise Malformed(f"results.csv: columns must be {','.join(columns)}")
        rows = []
        for x in r:
            if not x: continue
            if len(x) != len(columns): raise Malformed(f"results.csv: row {len(rows) + 1} has {len(x)} fields")
            rows.append(x)
            if len(rows) > MAX_ROWS: raise Malformed("results.csv: too many rows")
        return rows
    except (UnicodeDecodeError, csv.Error) as e: raise Malformed(f"results.csv: {type(e).__name__}")
MAGIC = (b"\x7fELF", b"MZ", b"\xcf\xfa\xed\xfe", b"\xce\xfa\xed\xfe", b"\xca\xfe\xba\xbe", b"\x00asm", b"PK\x03\x04", b"\x1f\x8b", b"\x80\x04\x95", b"\x80\x05\x95")
def binary(p):
    with open(p, "rb") as f: h = f.read(8)
    return h.startswith(MAGIC) or Path(p).suffix.lower() in (".so", ".dll", ".dylib", ".exe", ".pyc", ".o", ".a", ".pkl", ".pickle", ".jar", ".class", ".wasm")

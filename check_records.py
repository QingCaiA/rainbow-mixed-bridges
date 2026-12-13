"""Offline consistency check. Does not replace verify.py or kernel replay."""
import hashlib
from pathlib import Path
import re
import os
import sys

os.chdir(Path(__file__).resolve().parent)
if not __debug__:
    raise SystemExit("Run without -O")
log = Path("verification/check.txt").read_text(encoding="utf8")
assert log.endswith("PASS all checks\n")
assert "PASS fresh compilation" in log
assert "PASS kernel replay, 174 modules, 3406 declarations, 2758 theorem declarations" in log
assert "PASS transitive axiom audit for 3406 declarations" in log
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
digests = dict((p, h) for h, p in re.findall(r"^([a-f0-9]{64})  (.*)$", log, re.M))
expected = [p.as_posix() for p in Path("Rainbow").glob("*.lean")]
expected += ["Rainbow.lean", "verify.py", "lakefile.toml", "lake-manifest.json",
             "lean-toolchain", "Audit.lean", "Replay.lean"]
assert set(digests) == set(expected)
for p, digest in digests.items():
    assert sha(p) == digest, p
orig = Path("verification/upstream.tsv").read_text(encoding="utf8").splitlines()[1:]
assert len(orig) == 158
for entry in orig:
    p, digest = entry.split("\t")
    assert sha(p) == digest, p
names = re.findall(r"^#print axioms (\S+)", Path("Audit.lean").read_text(encoding="utf8"), re.M)
assert len(names) == len(set(names)) == 755
for name in names:
    assert "'"+name+"'" in log, name
results = []
for p in sorted(Path("Rainbow").glob("*106.lean")):
    ns = []
    for line in p.read_text(encoding="utf8").splitlines():
        if line.startswith("namespace "):
            ns.append(line.split()[1])
        elif line.startswith("end ") and ns:
            ns.pop()
        match = re.match(r"^(?:theorem|lemma) (\S+)", line)
        if not match:
            continue
        theorem = ".".join(ns + [match[1]])
        end = log.index("\n'"+theorem+"'")
        start = log.rindex("\n"+theorem, 0, end)
        results.append(log[start+1:log.index("\n",end+1)])
assert len(results) == 89
snapshot = "\n\n".join(results)+"\n"
file = Path("verification/statements.txt")
if sys.argv[1:] == ["--extract"]:
    file.write_bytes(snapshot.encode())
assert file.read_text(encoding="utf8") == snapshot
print(f"PASS {len(expected)} verification inputs, {len(orig)} upstream files, {len(results)} statements")

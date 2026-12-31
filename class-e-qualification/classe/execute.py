"""Controlled execution for the evidence verifier. Separate from all checks: the pipeline never calls it.
It limits time, memory and file size and gives an empty environment. It is NOT a sandbox: use a throw-away machine without secrets and network."""
import os, resource, subprocess, sys, time
from pathlib import Path
from .checks import rows
from .frozen import TOL_RERUN
def run(command, workdir, sid, authorize, cpu=7200, memory=4 * 2 ** 30, size=2 ** 30):
    if authorize != f"EXECUTE {sid}": raise PermissionError(f"not started. To allow it, pass exactly: --authorize 'EXECUTE {sid}'")
    if os.geteuid() == 0: raise PermissionError("not started: submitted programs are never run as root")
    def limit():
        os.setsid()
        for k, v in ((resource.RLIMIT_CPU, cpu), (resource.RLIMIT_AS, memory), (resource.RLIMIT_FSIZE, size), (resource.RLIMIT_CORE, 0), (resource.RLIMIT_NOFILE, 256)): resource.setrlimit(k, (v, v))
    t = time.time(); r = subprocess.run(list(command), cwd=workdir, env={"PATH": "/usr/bin:/bin", "HOME": str(workdir), "LANG": "C.UTF-8"}, stdin=subprocess.DEVNULL, capture_output=True, timeout=cpu * 2, preexec_fn=limit, shell=False)
    return dict(exit=r.returncode, seconds=round(time.time() - t, 2), stdout=r.stdout[-20000:].decode("utf-8", "replace"), stderr=r.stderr[-20000:].decode("utf-8", "replace"))
def compare(submitted, rerun):
    """Every row of the rerun must be in the submission with the same value. Few lines are enough, an empty rerun is not."""
    a, b = rows(Path(submitted))[0], rows(Path(rerun))[0]; off = [k for k in b if k not in a or abs(a[k] - b[k]) > TOL_RERUN]
    return dict(result="INCOMPLETE" if len(b) < 40 else "FAIL" if off else "PASS", rows=len(b), lines=len({k[0] for k in b}), different=[list(k) for k in off[:10]],
                note="Another processor or mathematical library can change the last digit and with it the path of a search. Before calling this a failure, repeat it on the kind of machine named in environment.json." if off else "")

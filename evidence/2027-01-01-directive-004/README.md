# January 1, 2027 — authenticated witness and local evaluator

**Result: Level 3 witness-observed completion, plus a signed local
fixed-result evaluation. Not independently evaluated at Level 4.**
The demo ran one harmless read-only fixture. The existing MCPGate
permit and witness protocol was carried over pinned mutual TLS 1.3 on
a local socket pair. The witness called the fixed operation directly.
A separate, owner-controlled evaluator process compared the returned
bytes with a fixed criterion without importing the executor. Both peers
and evaluator belonged to one administrator. No distinct physical hosts,
independent trust custody, candidate programs, production MCP deployment,
or scientific evaluation were demonstrated.

Local source milestone: `6934651db04aa09260b58595a49ae3f6ef70ceea`
(not a published source commit). Local checks: 15/15 transport/evaluator
tests, 26/26 existing witness regressions and 29/29 local package hashes.
The initial disconnect test rejected the interrupted connection but
expected EOF rather than reset; final tests cover both outcomes.
Absent client certificate, wrong hostname, wrong peer pins, suspect
evaluator bindings, duplicate bundles and insufficient evidence levels
were rejected. No previous milestone candidate is included here.

Scope: [MCPGate pilot](MCPGATE.md) · [ClawX lineage](CLAWX.md) ·
[PROOFLOOP evaluation boundary](PROOFLOOP.md).

RSI-X and CAIN-42: no new candidate results. D6 trusted execution,
D7-R1 research evidence eligibility and D8 scientific evaluation remain
blocked. The existing verified signed Class D frozen-engine reproduction
attestation for KSR-81R is not Class E independent scientific replication,
which remains open in the current evidence record. AGI is not established;
RSI remains experimental. None of this release changes that status.
The proposed next study measures verified downstream improvement per unit
of total compute, including failed proposals and evaluator cost. Compare
parent and mutated improvers with random and static search and frozen
policy ablations; use paired starts, predeclared multiplicity corrections
and evaluator-owned fresh holdouts. This is a design, not a result.

## Verify the published bytes

Download this dated directory from its Git commit, not loose files from
different revisions, then run `sha256sum -c SHA256SUMS` there. The
checksum list covers the published package; the signed bundle manifests
also bind their payload file sizes and digests. For an
independent signature check run the following in that same directory
(Python 3 and OpenSSL with Ed25519). Obtain/compare the public trust pins
separately before relying on key provenance: the supplied keys are
owner-generated demo keys, not a third-party trust root.

```sh
python3 - <<'PY'
import base64, hashlib, json, subprocess, tempfile
from pathlib import Path

def read(name):
    return json.loads(Path(name).read_bytes())

trust = read("trust.json")
witness = trust["witness"]
base = witness["phase1"]
keys = {"authorizer": base["authorizer_pem"], "executor": base["executor_pem"],
        "witness": witness["witness_pem"], "evaluator": trust["evaluator_pem"]}

with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    def verify(envelope, role):
        files = [root / name for name in ("key.pem", "body", "signature")]
        payload = base64.b64decode(envelope["body"], validate=True)
        detached = base64.b64decode(envelope["signature"], validate=True)
        for path, data in zip(files, [keys[role].encode("ascii"), payload, detached]):
            path.write_bytes(data)
        subprocess.run(["openssl", "pkeyutl", "-verify", "-pubin", "-inkey", files[0],
                        "-rawin", "-in", files[1], "-sigfile", files[2]],
                       check=True, capture_output=True)
        return json.loads(payload)

    permits = read("bundle/base/permit.json")
    verify(permits["authorization"], "authorizer")
    verify(permits["native"], "authorizer")
    for name in ("base/manifest", "base/receipt", "manifest", "invoke"):
        verify(read(f"bundle/{name}.json"), "executor")
    for name in ("challenge", "dispatch", "completion"):
        verify(read(f"bundle/{name}.json"), "witness")
    evaluation = verify(read("evaluation.json"), "evaluator")
    observed = hashlib.sha256(Path("bundle/base/result.json").read_bytes()).hexdigest()
    if evaluation["result_sha256"] != observed:
        raise SystemExit("evaluation/result mismatch")
    print("10 signatures verified; evaluation/result digest matches")
PY
```

These public steps recheck bytes and signatures only, not the full local
verifier's schema, freshness and replay decisions. The published result
is one literal message, `FIRME AI governed execution test`, not a benchmark
or a guarantee of a truthful executor or administrator.

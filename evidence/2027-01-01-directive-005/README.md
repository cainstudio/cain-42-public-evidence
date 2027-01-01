# January 1, 2027 — Directive 005 checkpoint fixture

**LEVEL 4: NOT ACHIEVED — INDEPENDENT ADMINISTRATIVE TRUST NOT ESTABLISHED.**
Directive 004 achieved Level 3 witness-observed completion, not Level 4.
The witness and evaluator shared one administrator. MCPGate demonstrated
one harmless governed operation, not a customer production deployment.
The compromised-executor and out-of-band execution risks remain unresolved.

Directive 005 added signed registration/closure records, signed key
registry revisions, an optional persistent replay ledger and offline
checking of actual bytes for the same fixed operation. These are local
fixture results. All signers shared one owner. No independent recorder
or time source, separate trust domain, production customer connector, or
new scientific result was demonstrated. Level 5 was not tested.

The complete local verifier passed 27 defensive cases plus 24 Phase 1,
26 witness and 15 evaluator/transport regressions. An isolated copy
with no executor/runtime or network access accepted the archived Level 3
fixture, rejected a replay into the same acceptance database and rejected
`--minimum 4`. Revocation, historical cutoff, key rotation, substituted
artifact and missing evidence checks were exercised with local test keys.
An executor alone cannot produce a valid witness signature under an
honest pinned trust root; a dishonest witness or owner may fabricate
consistent evidence. Omission checks cover an already registered attempt,
not unregistered actions or arbitrary host behavior.

Local source seal `496036fe06841e425b0c22d835351b7795b93f88`
(source not included), exact-cover local manifest SHA-256
`5a8fde7b037afa7927ad3dded59f66aa061a4ef9999e17094d966abbcdddd083`.
The published package contains only this note, the data fixture, ephemeral
public keys and checksums. No predecessor package, private signing
material, restricted engine, holdout, or raw diagnostic was included.
D6, D7-R1 and D8 still block new RSI-X candidate execution.

## Recheck the published fixture

From this directory at a single Git commit, run
`sha256sum --strict -c SHA256SUMS`. Public pin file SHA-256:
`d739e3b043215917a551cc33cf6e7531f041eb0cf5157bb46e97717e33508603`.
Public pinned checkpoint envelope SHA-256:
`a202b0bd55abc1e633ef56d55b35ae8fff121203780a68f4006a12255ad00404`.
Perform this signature and closure-binding check with Python 3 and
OpenSSL with Ed25519 support:

```sh
python3 - <<'PY'
import base64, hashlib, json, subprocess, tempfile
from pathlib import Path

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()

def dig(raw):
    return hashlib.sha256(raw).hexdigest()

def read(name):
    return json.loads(Path(name).read_bytes())

def require(condition, message):
    if not condition:
        raise SystemExit(message)

pin_bytes = Path("pins.json").read_bytes()
require(dig(pin_bytes) == "d739e3b043215917a551cc33cf6e7531f041eb0cf5157bb46e97717e33508603",
        "pin digest differs from sealed fixture")
pins = json.loads(pin_bytes)
trust = pins["trust"]
witness = trust["witness"]
base = witness["phase1"]
package = Path("package")
with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    def verify(envelope, pem):
        files = [root / name for name in ("key.pem", "body", "signature")]
        body = base64.b64decode(envelope["body"], validate=True)
        sig = base64.b64decode(envelope["signature"], validate=True)
        for path, data in zip(files, [pem.encode("ascii"), body, sig]):
            path.write_bytes(data)
        subprocess.run(["openssl", "pkeyutl", "-verify", "-pubin", "-inkey", files[0],
                        "-rawin", "-in", files[1], "-sigfile", files[2]], check=True)
        return json.loads(body)

    permits = read(package / "bundle/base/permit.json")
    for name in ("authorization", "native"):
        verify(permits[name], base["authorizer_pem"])
    for name in ("base/manifest", "base/receipt", "manifest", "invoke"):
        verify(read(package / f"bundle/{name}.json"), base["executor_pem"])
    for name in ("challenge", "dispatch", "completion"):
        verify(read(package / f"bundle/{name}.json"), witness["witness_pem"])
    evaluation = verify(read(package / "evaluation.json"), trust["evaluator_pem"])
    observed = (package / "bundle/base/result.json").read_bytes()
    require(observed == b'{"message":"FIRME AI governed execution test"}'
            and evaluation["result_sha256"] == dig(observed), "result binding mismatch")
    revision, = read(package / "revisions.json")
    verify(revision, pins["root_pem"])
    require(dig(canonical(revision)) == pins["revision_head"], "revision pin mismatch")
    first, last = read(package / "checkpoints.json")
    reg, close = (verify(event, pins["checkpoint_pem"]) for event in (first, last))
    require(dig(canonical(last)) == pins["checkpoint_head"]
            and close["previous"] == dig(canonical(first))
            and [reg["sequence"], close["sequence"]] == [1, 2], "checkpoint chain mismatch")
    inventory = read(package / "manifest.json")
    for name, meta in inventory["files"].items():
        raw = (package / name).read_bytes()
        require(meta == {"bytes": len(raw), "sha256": dig(raw)}, "manifest file mismatch")
    for name in ("checkpoints.json", "revisions.json"):
        del inventory["files"][name]
    require(close["subject"]["inventory_sha256"] == dig(canonical(inventory)),
            "checkpoint payload mismatch")
    print("13 signatures, fixed result and checkpoint payload verified")
PY
```

Run the snippet only on the SHA-256-verified archive above. These public
commands check the fixture, not the full policy/replay verifier or current
revocation status. With the separately held sealed local workspace,
the full command is `python3 -E -B -m directive005.verify
directive005/evidence/package --pins directive005/evidence/pins.json
--pin-sha256 d739e3b043215917a551cc33cf6e7531f041eb0cf5157bb46e97717e33508603`.
In an actual deployment, obtain the latest pinned journal and trust
revision from separate operators, not from an executor's export.

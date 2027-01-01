# MCPGate — narrow pilot scope

The local fixture reuses the native MCPGate policy evaluator, scope-bound
signed permits, expiry and nonce checks. It demonstrates an authenticated
witness carrier, signed receipt, witness and local evaluation evidence.
It does not demonstrate a customer connector, general MCP compatibility,
enterprise key custody or production security.

Proposed evaluation: one customer-managed, read-only tool. Confirm an
authenticated user/agent identity, tenant and exact tool schema; use a
backing credential with no write rights. Pin policy and public trust
independently, test authorization denial and replay, keep externally
controlled audit history, and verify the signed evidence export offline.
Require fail-closed witness unavailability, recovery without retry of a
spent permit, trusted administration and separately approved deployment.
No customer was contacted or enrolled.

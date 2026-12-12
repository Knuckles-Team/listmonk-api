# CONN-LISTMONK-API-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-LISTMONK-API-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-LISTMONK-API-CONNECTOR-CONTENT-R002` | `tests/test_pack_extends_core.py` | No core term is redeclared and no retired IRI base remains. |

## Row test entries

- `CONN-LISTMONK-API-CONNECTOR-CONTENT-R003.1`: `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned; the regenerating change adds the test): every listed operation is served by exactly one typed tool with its contract, link and location, and a second generation pass is byte-identical to the committed surface.
- `CONN-LISTMONK-API-CONNECTOR-CONTENT-R003.2`: `tests/test_surface_contracts.py::test_method_mismatches_are_reconciled` (planned; the regenerating change adds the test): every served binding's `(verb, path)` pair matches the pinned Listmonk API specification for its operation, and a second generation pass is byte-identical to the committed surface.


## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-LISTMONK-API-CONNECTOR-CONTENT-R003.1` | n/a: the generation validates the pinned Listmonk API specification before any surface change | n/a: the generation input is the pinned specification; a missing or unparsable specification refuses the generation before any surface changes | n/a: regeneration is a single build-time pass; no runtime state | `CONN-LISTMONK-API-CONNECTOR-CONTENT-R003.1` (a partially regenerated surface is never committed; the pass is all-or-nothing and the suite must stay green) | `CONN-LISTMONK-API-CONNECTOR-CONTENT-R003.1` (regeneration is deterministic: same input specification, byte-identical output) | n/a: no runtime limit; the generation budget is set by the builder, not the served surface | n/a: the tool surface is the boundary; upstream auth stays with the existing token handling | `CONN-LISTMONK-API-CONNECTOR-CONTENT-R003.1` (a regeneration against a new specification version re-points the pinned specification and re-proves the row) |
| `CONN-LISTMONK-API-CONNECTOR-CONTENT-R003.2` | n/a: the generation validates the pinned Listmonk API specification before any surface change | n/a: the generation input is the pinned specification; a missing or unparsable specification refuses the generation before any surface changes | n/a: regeneration is a single build-time pass; no runtime state | `CONN-LISTMONK-API-CONNECTOR-CONTENT-R003.2` (a partially regenerated surface is never committed; the pass is all-or-nothing and the suite must stay green) | `CONN-LISTMONK-API-CONNECTOR-CONTENT-R003.2` (regeneration is deterministic: same input specification, byte-identical output) | n/a: no runtime limit; the generation budget is set by the builder, not the served surface | n/a: the tool surface is the boundary; upstream auth stays with the existing token handling | `CONN-LISTMONK-API-CONNECTOR-CONTENT-R003.2` (a regeneration against a new specification version re-points the pinned specification and re-proves the row) |

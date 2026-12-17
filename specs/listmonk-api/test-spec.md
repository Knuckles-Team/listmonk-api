# CONN-LISTMONK-API — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Level | Setup and input | Expected observation | Evidence |
|---|---|---|---|---|---|
| T-001 | `CONN-LISTMONK-API-R001` | Unit | Client built with token `abc` and username `arbora-mcp`. | The header reads `token arbora-mcp:abc`. | `tests/test_token_auth.py::test_header_uses_token_scheme_with_username` |
| T-002 | `CONN-LISTMONK-API-R001` | Unit | Same client. | The header does not start with `Bearer`. | `tests/test_token_auth.py::test_header_never_uses_bearer` |
| T-003 | `CONN-LISTMONK-API-R002` | Unit | Token `arbora-mcp:abc`. | The header carries it unchanged. | `tests/test_token_auth.py::test_combined_user_token_is_used_as_given` |
| T-004 | `CONN-LISTMONK-API-R002` | Unit | Token `abc`, no username. | The header reads `token abc`. | `tests/test_token_auth.py::test_token_without_username_is_sent_as_given` |
| T-005 | `CONN-LISTMONK-API-R003` | Integration | `get_client` with `LISTMONK_USERNAME` set. | The header reads `token arbora-mcp:abc`. | `tests/test_token_auth.py::test_auth_client_reads_listmonk_username` |

## Negative and boundary cases

An empty username with a bare token sends the bare token. No case sends `Bearer`.

## Quality and release proof

Run `pytest tests/test_token_auth.py`. Run `pipelines-hook spec-standard`.
| T-006 | `CONN-LISTMONK-API-R004` | `tests/test_fleet_name.py::test_connector_name_is_the_fleet_name` | Every connector name in the package is `listmonk-mcp`. |

## Row test entries

- `CONN-LISTMONK-API-R005`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.
- `CONN-LISTMONK-API-R006`: `tests/test_listmonk_campaign_manager_prompt.py::test_every_gated_tool_needs_approval_and_the_never_rules_hold` — serves the prompt through the real MCP server, asserts the surface check reports no finding, every tool the prompt names is served and bound by a contract, the status change is gated by an approval naming the exact campaign id, audience and time, and a prompt naming an unserved tool is refused.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-LISTMONK-API-R005` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-LISTMONK-API-R005` (the bound test fails when the installed scion-sdk leaves a declared range) |
| `CONN-LISTMONK-API-R006` | `CONN-LISTMONK-API-R006` | n/a: the prompt is static data served by the existing content registration | n/a: the prompt holds no state; calls run one at a time after the audience reads | n/a: an upstream refusal is reported and stops the run | n/a: re-running creates a new draft only after the duplicate check asks | n/a: the prompt sets no limit of its own | `CONN-LISTMONK-API-R006` | n/a: removing the prompt, the role and the link restores the prior surface |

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

- `CONN-LISTMONK-API-R005`: `tests/test_scion_0_17.py::test_the_scion_sdk_0_17_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.17.1,<0.18, reads uv.lock for a resolved 0.17.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.
- `CONN-LISTMONK-API-R011`: `tests/test_reviewed_effects.py::test_every_served_tool_has_its_reviewed_effect` builds the server, and asserts the two hints of every tool and that exactly the destructive tools take `confirm`.
- `CONN-LISTMONK-API-R012`: `tests/test_reviewed_effects.py::test_a_stop_tool_takes_no_argument_that_could_start_a_mailing` asserts the arguments of the three tools; `::test_each_tool_sends_exactly_its_own_status` asserts the request of each one.
- `CONN-LISTMONK-API-R010.1`: `tests/test_outreach_campaign.py::test_the_capability_is_declared_and_start_tools_are_destructive` (planned, L1). Expected: The host binds the capability, and each start tool is destructive. Refusals asserted: none.
- `CONN-LISTMONK-API-R010.2`: `tests/test_outreach_campaign.py::test_the_draft_equals_the_approved_digests` (planned, L1). Expected: A draft exists whose text and audience digests equal the approved ones. Refusals asserted: UNSUBSCRIBE_LINK_MISSING, POSTAL_ADDRESS_MISSING, TOO_MANY_ITEMS, DIGEST_MISMATCH.
- `CONN-LISTMONK-API-R010.3`: `tests/test_outreach_campaign.py::test_a_lost_answer_never_starts_twice` (planned, L1). Expected: The campaign starts once from draft, a paused one goes on with equal digests, and the state is readable. Refusals asserted: DIGEST_MISMATCH, CAMPAIGN_NOT_DRAFT, CAMPAIGN_NOT_FOUND.
- `CONN-LISTMONK-API-R010.4`: `tests/test_outreach_campaign.py::test_every_opt_out_since_a_time_returns_once` (planned, L1). Expected: Each opt-out since the given time returns once with its reason. Refusals asserted: INVALID_INPUT.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-LISTMONK-API-R005` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-LISTMONK-API-R005` (the bound test fails when a pin leaves the 0.17 line or the lock resolves another line) |
| `CONN-LISTMONK-API-R011` | n/a: the row takes no input | n/a: the declarations are part of the package | n/a: the declarations are constants | n/a: the server builds whole or not at all | n/a: listing tools is a pure read | n/a: no request is sent | `CONN-LISTMONK-API-R011` (a destructive call without a confirmation is refused) | `CONN-LISTMONK-API-R011` (a new or renamed tool fails the test until it is reviewed) |
| `CONN-LISTMONK-API-R012` | `CONN-LISTMONK-API-R012` (no tool takes a status, so a wrong one cannot be sent) | n/a: the client raises the error of an unreachable listmonk, as for every call | n/a: listmonk decides the order of two status changes | n/a: one request | `CONN-LISTMONK-API-R012` (the same call sets the same status) | n/a: the client timeout bounds the request, as for every call | `CONN-LISTMONK-API-R011` (each of the three asks for a confirmation) | `CONN-LISTMONK-API-R012` (the free status tool is gone, and the start tool carries its two uses) |
| `CONN-LISTMONK-API-R010.1` | The content check fails the build and names the file (`CONN-LISTMONK-API-R010.1`) | A missing named tool or skill fails the build (`CONN-LISTMONK-API-R010.1`) | n/a: packaged files are read-only at run time | n/a: the package builds whole or not at all | Two generations give the same bytes (`CONN-LISTMONK-API-R010.1`) | n/a: the content is a fixed set of packaged files | n/a: packaged content is public and holds no credential | A new release replaces the content by digest and the last good release keeps serving on a refusal (`CONN-LISTMONK-API-R010.1`) |
| `CONN-LISTMONK-API-R010.2` | A bad argument refuses at the preview and nothing is written (`CONN-LISTMONK-API-R010.2`) | An unreachable upstream refuses and nothing is assumed written (`CONN-LISTMONK-API-R010.2`) | The preview binds the current record, and a changed record refuses the write (`CONN-LISTMONK-API-R010.2`) | A partial result names each written and each unwritten item (`CONN-LISTMONK-API-R010.2`) | A repeat with the same idempotency key returns the first result (`CONN-LISTMONK-API-R010.2`) | The batch cap refuses a larger request before the first call (`CONN-LISTMONK-API-R010.2`) | The write runs only on a confirmed plan and the service account permission (`CONN-LISTMONK-API-R010.2`) | n/a: the write keeps no local state to migrate |
| `CONN-LISTMONK-API-R010.3` | A bad argument refuses at the preview and nothing is written (`CONN-LISTMONK-API-R010.3`) | An unreachable upstream refuses and nothing is assumed written (`CONN-LISTMONK-API-R010.3`) | The preview binds the current record, and a changed record refuses the write (`CONN-LISTMONK-API-R010.3`) | A partial result names each written and each unwritten item (`CONN-LISTMONK-API-R010.3`) | A repeat with the same idempotency key returns the first result (`CONN-LISTMONK-API-R010.3`) | The batch cap refuses a larger request before the first call (`CONN-LISTMONK-API-R010.3`) | The write runs only on a confirmed plan and the service account permission (`CONN-LISTMONK-API-R010.3`) | n/a: the write keeps no local state to migrate |
| `CONN-LISTMONK-API-R010.4` | A bad argument refuses before any upstream call (`CONN-LISTMONK-API-R010.4`) | An unreachable upstream answers a typed refusal and no partial success (`CONN-LISTMONK-API-R010.4`) | n/a: the call reads and holds no shared state | A failed page is named in the result with the pages already read (`CONN-LISTMONK-API-R010.4`) | A repeated read is safe and changes nothing (`CONN-LISTMONK-API-R010.4`) | The call timeout and the page cap bound the read (`CONN-LISTMONK-API-R010.4`) | The upstream permission of the service account decides, and a denial is typed (`CONN-LISTMONK-API-R010.4`) | A new upstream field is ignored until the contract names it (`CONN-LISTMONK-API-R010.4`) |

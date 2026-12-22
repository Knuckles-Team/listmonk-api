# CONN-LISTMONK-API — listmonk API-user authentication

## Outcome

The connector must authenticate to listmonk as an API user.
Every request must carry `Authorization: token <user>:<token>`.

## Scope and owner

The `listmonk-api` repository owns listmonk API calls and their authentication header.
The shared connector SDK owns transport, TLS, and error types.
The shared pipelines repository owns quality gates and delivery rendering.

Component: Connector integration
Part: conn.business.listmonk-api — listmonk-api
Code: ../../listmonk_api/api/api_client_base.py ../../listmonk_api/auth.py ../../tests/test_token_auth.py

## Non-goals

This specification grants no service access and creates no credentials.
The connector must not log the token.

## Why a new spec

The repository holds no local spec. The search of `specs/` found only the template.
No other owner states the listmonk authentication scheme.

## Requirements

See [requirements.md](requirements.md), [plan.md](plan.md), and [test-spec.md](test-spec.md).

- **FR-005**: A campaign starts once for the approved text and audience, and opt-outs are read back. Rows: `CONN-LISTMONK-API-R010`.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## Overlap check

Considered: `twenty-mcp` (it holds prospects and drafts and sends nothing), the mail connectors of the fleet (personal mailboxes without list unsubscribe) and `erpnext-agent` (business documents). None sends list mail with an unsubscribe record, so this connector does.

## Cross-connector use cases

### CQ-1 — Which campaigns report on a given incident?

Classes: `Campaign` here, `Incident` from `servicenow-api`, `Channel` from `mattermost-mcp`.

- Join keys: the incident key `incident:<number>` of the `incident-timeline-link` contract, read from the campaign name, tags and list names.
- OWL: the reference edge `timelineOf` points at the key node the incident anchor also points at; the engine derives `timelineChannel` over it, and every range is a declared core class.
- SHACL: a key node carries one `contract` and one `key`; a campaign names each incident once.
- UQL: match the incident record's key node and return the campaigns and chat channels that reference it, ordered by send time.

### CQ-2 — Which subscription lists carry change notices for a change request?

Classes: `SubscriptionList` and `Campaign` here, `ChangeRequest` from `servicenow-api`, `SecurityIncident` from `microsoft-agent`.

- Join keys: the change key `change:<number>` and the incident key `incident:<number>` of the same contract.
- OWL: `timelineOf` on the campaign and `hasLinkKey` on the change meet at one key node.
- SHACL: a change number carries the `CHG` prefix and a campaign names at most one change per tag.
- UQL: match the change key node and return the campaigns, their lists and the change record.

### CQ-3 — Which incidents have no communication sent?

Classes: `Campaign` here, `Incident` from `servicenow-api`, `PrivacyIncident` from `onetrust-api`.

- Join keys: the incident key `incident:<number>`.
- OWL: the absence of a `timelineOf` edge on a key node that an incident anchors is the answer.
- SHACL: every incident with a usable number has one key node.
- UQL: match incident key nodes with no campaign reference and return the incident and its opening time.

## User Scenarios & Testing

### User Story 1 - listmonk API-user authentication (Priority: P1)

The connector must authenticate to listmonk as an API user.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-LISTMONK-API-R001` (token scheme) is exercised, **Then** `tests/test_token_auth.py::test_header_uses_token_scheme_with_username` and `::test_header_never_uses_bearer` must pass.
2. **Given** the connector is configured, **When** the behaviour of row `CONN-LISTMONK-API-R002` (credential shapes) is exercised, **Then** `tests/test_token_auth.py::test_combined_user_token_is_used_as_given` and `::test_token_without_username_is_sent_as_given` must pass.
3. **Given** the connector is configured, **When** the behaviour of row `CONN-LISTMONK-API-R003` (wiring) is exercised, **Then** `tests/test_token_auth.py::test_auth_client_reads_listmonk_username` must observe the header through `get_client`.

### User Story 2 - Send an approved campaign once (Priority: P2)

A small business sends an approved text to an approved audience and respects each opt-out.

**Acceptance Scenarios**:

1. **Given** an approved text, **When** the draft differs by one character, **Then** the start refuses (`CONN-LISTMONK-API-R010.3`).
2. **Given** an unsubscribe, **When** the opt-outs are read, **Then** the contact returns once (`CONN-LISTMONK-API-R010.4`).

### Edge Cases

- If `CONN-LISTMONK-API-R001` is not met, its proving test fails: token scheme.
- If `CONN-LISTMONK-API-R002` is not met, its proving test fails: credential shapes.
- If `CONN-LISTMONK-API-R003` is not met, its proving test fails: wiring.
- A recipient unsubscribes between the draft and the start: the service leaves the address out (`CONN-LISTMONK-API-R010.2`).

## Requirements

- **FR-001**: Token scheme. Rows: `CONN-LISTMONK-API-R001`.
- **FR-002**: Credential shapes. Rows: `CONN-LISTMONK-API-R002`.
- **FR-003**: Wiring. Rows: `CONN-LISTMONK-API-R003`.
- **FR-004**: Fleet name. Rows: `CONN-LISTMONK-API-R004`.

## Success Criteria

- **SC-001**: `tests/test_token_auth.py::test_header_uses_token_scheme_with_username` and `::test_header_never_uses_bearer` must pass. Rows: `CONN-LISTMONK-API-R001`.
- **SC-002**: `tests/test_token_auth.py::test_combined_user_token_is_used_as_given` and `::test_token_without_username_is_sent_as_given` must pass. Rows: `CONN-LISTMONK-API-R002`.
- **SC-003**: `tests/test_token_auth.py::test_auth_client_reads_listmonk_username` must observe the header through `get_client`. Rows: `CONN-LISTMONK-API-R003`.
- **SC-004**: Every connector name in the package is `listmonk-mcp`. Rows: `CONN-LISTMONK-API-R004`.
- **SC-005**: No campaign starts with a text or an audience that differs from the approval. Rows: `CONN-LISTMONK-API-R010.3`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-LISTMONK-API-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-LISTMONK-API-R002` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-LISTMONK-API-R003` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-LISTMONK-API-R004` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |

## Overlap check

Considered: `twenty-mcp` (it holds prospects and drafts and sends nothing), the mail connectors of the fleet (personal mailboxes without list unsubscribe) and `erpnext-agent` (business documents). None sends list mail with an unsubscribe record, so this connector does.

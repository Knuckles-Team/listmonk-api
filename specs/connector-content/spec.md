# CONN-LISTMONK-API-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.business.listmonk-api — listmonk-api

Owner: listmonk-api. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `listmonk-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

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

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `listmonk-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-LISTMONK-API-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.
2. **Given** the connector is configured, **When** the behaviour of row `CONN-LISTMONK-API-CONNECTOR-CONTENT-R002` (pack extends only the core ontology) is exercised, **Then** no core class or property is redeclared and no retired IRI base remains. Test: `tests/test_pack_extends_core.py::test_pack_declares_no_core_term`.

### Edge Cases

- If `CONN-LISTMONK-API-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.
- If `CONN-LISTMONK-API-CONNECTOR-CONTENT-R002` is not met, its proving test fails: pack extends only the core ontology.

## Requirements

- **FR-001**: Default content. Rows: `CONN-LISTMONK-API-CONNECTOR-CONTENT-R001`.
- **FR-002**: Pack extends only the core ontology. Rows: `CONN-LISTMONK-API-CONNECTOR-CONTENT-R002`.
- **FR-003**: Campaign manager agent: turn a newsletter request into a reviewed campaign. Rows: `CONN-LISTMONK-API-CONNECTOR-CONTENT-R006`.
- **FR-004**: Operator agent: maintain lists, subscribers, templates, media and campaign records. Rows: `CONN-LISTMONK-API-CONNECTOR-CONTENT-R007`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-LISTMONK-API-CONNECTOR-CONTENT-R001`.
- **SC-002**: No pack term redeclares a core term and no retired IRI base remains. Rows: `CONN-LISTMONK-API-CONNECTOR-CONTENT-R002`.
- **SC-003**: The prompt `listmonk-campaign-manager` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-LISTMONK-API-CONNECTOR-CONTENT-R006`.
- **SC-004**: The prompt `listmonk-mcp-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-LISTMONK-API-CONNECTOR-CONTENT-R007`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-LISTMONK-API-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-LISTMONK-API-CONNECTOR-CONTENT-R002` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-LISTMONK-API-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-LISTMONK-API-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |

# CONN-LISTMONK-API-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-LISTMONK-API-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-LISTMONK-API-CONNECTOR-CONTENT-R002 Pack extends only the core ontology.
- [ ] T003 [US1] CONN-LISTMONK-API-CONNECTOR-CONTENT-R003.1 Regenerate the client and the served surface from the pinned Listmonk API specification so the 123 unbound operations are served; bound test `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned).
- [ ] T004 [US1] CONN-LISTMONK-API-CONNECTOR-CONTENT-R003.2 Regenerate the client and the served surface from the pinned Listmonk API specification so the 4 method-mismatched bindings match the specification's methods; bound test `tests/test_surface_contracts.py::test_method_mismatches_are_reconciled` (planned).
- [x] T005 [US1] CONN-LISTMONK-API-CONNECTOR-CONTENT-R004 Campaigns reference the incident timeline link.
- [ ] T006 [US1] CONN-LISTMONK-API-CONNECTOR-CONTENT-R005 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T007 [US1] CONN-LISTMONK-API-CONNECTOR-CONTENT-R006 Campaign manager agent: turn a newsletter request into a reviewed campaign.
- [ ] T008 [US1] CONN-LISTMONK-API-CONNECTOR-CONTENT-R007 Operator agent: maintain lists, subscribers, templates, media and campaign records.
- [ ] T009 [US1] CONN-LISTMONK-API-CONNECTOR-CONTENT-R008 The connector declares what it provides to the core.
- [ ] T010 [US1] CONN-LISTMONK-API-CONNECTOR-CONTENT-R009 Every hand-written tool states its effect: read, write or destructive.

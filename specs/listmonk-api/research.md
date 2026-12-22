# CONN-LISTMONK-API — Research

## Grounding

- Start: `listmonk_api/api/api_client_campaigns.py:44` (`_set_campaign_status`) changes the state of a campaign.
- Dispatch: `listmonk_api/mcp_server.py:220` (`_dispatch_campaign_action`) lets a caller set the state today; `CONN-LISTMONK-API-R010.1` makes the effect visible to the gate.

## Assumptions

- A-1: The service adds its own unsubscribe page and stores the opt-out. Status: decided D-2. Decision: the connector reads the states `blocklisted` and `unsubscribed` and the bounce list of the service and keeps no list of its own. The public interface document names `subscription_status` on the subscriber read and `GET /api/bounces` (read 2026-12-21).

## Gap sweep

- crud: n/a: the connector stores no record
- consumers: `CONN-LISTMONK-API-R010.1`
- config: n/a: no new setting
- docs: n/a: the tool descriptions and the README table document the tools
- observability: n/a: the SDK records each call without its values
- security-privacy: `CONN-LISTMONK-API-R010.4`
- performance: `CONN-LISTMONK-API-R010.2`
- deploy: n/a: a connector release carries it
- non-goals: n/a: the connector decides no eligibility

## Contradictions

- same-repo: none found
- cross-repo-index: none found
- constitution: none found
- ecosystem-boundaries: none found

## Decisions

- D-1: A private list per campaign makes the audience exact and auditable.
- D-2: The connector sends only what the digests prove.
- D-3: Design of `CONN-LISTMONK-API-R010`: one module `listmonk_api/outreach_tools.py`, four thin tools, no state.

## Alternatives

- Transactional messages for campaigns. Rejected: they carry no unsubscribe link of the service.

## Review

- Author: spec group home
- Reviewer: pending

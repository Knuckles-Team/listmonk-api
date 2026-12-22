# CONN-LISTMONK-API — Quickstart

The shortest path that shows the served behaviour working. No command needs a listmonk server.

- `CONN-LISTMONK-API-R001`: run `pytest tests/test_token_auth.py`.
- `CONN-LISTMONK-API-R011`: run `pytest tests/test_reviewed_effects.py::test_every_served_tool_has_its_reviewed_effect`.
- `CONN-LISTMONK-API-R012`: run `pytest tests/test_reviewed_effects.py -k "stop_tool or own_status"`.

## Scenario

The connector prepares a campaign for an approved audience, starts it once on the call of the host gate, and reports opt-outs and results.

## Campaigns run only through the outreach gate

The planned tests of `CONN-LISTMONK-API-R010` run with recorded answers:

```sh
uv run pytest tests/test_outreach_campaign.py
```

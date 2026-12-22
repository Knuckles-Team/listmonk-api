# CONN-LISTMONK-API — Quickstart

The shortest path that shows the served behaviour working. No command needs a listmonk server.

- `CONN-LISTMONK-API-R001`: run `pytest tests/test_token_auth.py`.
- `CONN-LISTMONK-API-R011`: run `pytest tests/test_reviewed_effects.py::test_every_served_tool_has_its_reviewed_effect`.
- `CONN-LISTMONK-API-R012`: run `pytest tests/test_reviewed_effects.py -k "stop_tool or own_status"`.

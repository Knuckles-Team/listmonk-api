# CONN-LISTMONK-API — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

`BaseApiClient` in `listmonk_api/api/api_client_base.py` owns the HTTP session and its headers. `get_client` in `listmonk_api/auth.py` builds the client from settings. The fix reuses both. It adds one helper, `build_authorization`, and no second client. listmonk API users authenticate with `Authorization: token <user>:<token>`. It rejects `Bearer` with 403. `build_authorization` builds the value from the token and username. `get_client` reads `LISTMONK_USERNAME` and passes it to the client.

## Technical Context

- **Language/Version**: Python 3.14 (floor 3.12)
- **Primary Dependencies**: scion-sdk, fastmcp
- **Storage**: N/A; the connector stores nothing
- **Testing**: pytest; the proof level each row names
- **Target Platform**: Linux containers
- **Project Type**: connector (MCP server)
- **Performance Goals**: N/A
- **Constraints**: one tool per API operation; shared capabilities come from the SDK
- **Scale/Scope**: 4 rows

## Constitution Check

- One owner per concept: pass. The connector owns one external system's calls, mappings and tools only.
- Connectors depend on the SDK and are called through arbora: pass.
- No ratchets: pass. The rows add no suppression.

## Project Structure

```text
listmonk_api/api/api_client_base.py  existing
pyproject.toml  existing
```

## Phase 0: Research

No unknowns. Each row names the code it touches.

## Phase 1: Design

### Interfaces and data model

No tool, wire, or schema change. The settings keys are unchanged.
`LISTMONK_USERNAME` is now read. The token is never logged.

### Live integration path

An MCP tool calls an `Api` method. The method calls `get` or `post` on the session.
`BaseApiClient.__init__` sets the header at `api_client_base.py` through `build_authorization`.
`get_client` at `auth.py:20` passes the username.

### Quality and release gates

Run `pytest tests/test_token_auth.py` with a faked session. No network is used.
Run `pipelines-hook spec-standard` and `pipelines-hook spec-status --write`.

### Risks, alternatives, and decisions

Accepting a combined `user:token` keeps existing deployments that stored that shape working.

### Reviewed effects and the campaign tools (CONN-LISTMONK-API-R011, CONN-LISTMONK-API-R012)

- **Owner:** this connector. It knows what each call does to listmonk; the SDK owns the declaration, the hints and the confirmation.
- **Cohesion:** the declaration sits on the client method that sends the request. `EFFECTS` in `listmonk_api/connector_contracts.py` holds only the two tools that the method declaration does not cover.
- **Dependency direction:** the tools call the client methods, and the client calls the SDK transport. Nothing new points the other way.
- **Interface depth:** none, the design is concrete code. Three client methods replace one: `start_campaign`, `pause_campaign` and `cancel_campaign`. Each sends one request.
- **Special cases:** none. No tool takes a status, so no code has to refuse a wrong one.
- **State:** listmonk owns the status of a campaign and decides which change is legal. The connector stores none.
- **Environment:** none. The effects are part of the package and no setting changes them.

### Campaigns run only through the outreach gate (CONN-LISTMONK-API-R010)

- **Owner:** this connector; the change sits in `listmonk_api/outreach_tools.py` (new).
- **Cohesion:** one module `listmonk_api/outreach_tools.py`, three new thin tools and the existing start tool, no state.
- **Dependency direction:** The tools call the client methods, and the client calls the SDK transport. Nothing imports another connector.
- **Interface depth:** 4 rows, each with one small tool contract or one packaged file. Call sites: the served tools and their tests.
- **Special cases:** None beyond the typed refusals of the rows.
- **State:** None. The upstream system holds every record.
- **Environment:** Offline tests with recorded answers; one live read needs the settings of the connector.

## Phase 2: Task approach

`tasks.md` holds one task line per row, producer first.

The tasks of `CONN-LISTMONK-API-R010` follow the row order: declaration first, tools next, the packaged prompt last.

## Complexity Tracking

None. The constitution check passed.

## Build contract

The repository pre-commit hooks apply: `ruff-format`, `connector-standard`, `secrets`, `tests-fast`. Each row names its proving test. No suppression and no duplicate implementation.

## Production caller chain

1. `CONN-LISTMONK-API-R001`: the listmonk-mcp console script (pyproject.toml scripts, scion_sdk.cli:serve) loads the scion_sdk.connector entry point listmonk_api/__init__.py::connector, which registers listmonk_api/mcp_server.py tool functions that call the client built by listmonk_api/auth.py::get_client.
2. `CONN-LISTMONK-API-R002`: the listmonk-mcp console script (pyproject.toml scripts, scion_sdk.cli:serve) loads the scion_sdk.connector entry point listmonk_api/__init__.py::connector, which registers listmonk_api/mcp_server.py tool functions that call the client built by listmonk_api/auth.py::get_client.
3. `CONN-LISTMONK-API-R003`: the listmonk-mcp console script (pyproject.toml scripts, scion_sdk.cli:serve) loads the scion_sdk.connector entry point listmonk_api/__init__.py::connector, which registers listmonk_api/mcp_server.py tool functions that call the client built by listmonk_api/auth.py::get_client.
4. `CONN-LISTMONK-API-R004`: the scion_sdk.connector entry point listmonk-mcp in pyproject.toml resolves to listmonk_api/__init__.py::connector, and listmonk_api/kg_ingest.py::ingest_entities and ingest_documents submit through the listmonk_api/kg_ingest.py::_BINDING IngestBinding (line 28) reached by the listmonk_ingest tool in listmonk_api/mcp_server.py.
5. `CONN-LISTMONK-API-R011`: the listmonk-mcp console script (scion_sdk.cli:serve) loads listmonk_api/__init__.py::connector, which registers each public method of ListmonkAPI as one tool; the declaration on the method sets the hints and the confirmation.
6. `CONN-LISTMONK-API-R012`: the listmonk-mcp console script (scion_sdk.cli:serve) loads listmonk_api/__init__.py::connector, which registers each public method of ListmonkAPI as one tool; `start_campaign`, `pause_campaign` and `cancel_campaign` in listmonk_api/api/api_client_campaigns.py send the status.

The rows of `CONN-LISTMONK-API-R010` start at the host call, reach the served tool and end at the client method that each row names.

## Cross-repo seams

- Contract — shared vocabulary, roles and write rules: `CONN-LISTMONK-API-R010.1`. Contract: [household-and-outreach-seam.md](contracts/household-and-outreach-seam.md).

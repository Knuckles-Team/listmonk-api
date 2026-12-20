# Listmonk

Connects to Listmonk: list subscribers and campaigns, read open and click stats, create lists, upload media, and send messages.

**Ask your agent**

- How many subscribers are on the newsletter list?
- What were the open rates for the last campaign?
- Which templates do we have for the weekly email?

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="Listmonk tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install listmonk-api
```

**What needs your approval.** Anything that changes data asks first, for example `listmonk_create_campaign`, `listmonk_create_list`, `listmonk_create_subscriber`, `listmonk_delete_campaign`.

## Overview

The [spec delivery dashboard](spec-delivery/) reports the generated delivery
status for this connector.

`listmonk-api` wraps Listmonk's REST API with a typed, modular Python client and a
deterministic MCP tool surface, and ships a Pydantic-AI agent server for conversational
automation. It provides:

- **`ListmonkAPI`** — a delegated-subclassing client that aggregates dedicated
  sub-API managers for subscribers, lists, campaigns, media, templates, imports, and
  transactional messaging.
- **Action-routed MCP tools** — togglable tool modules that group related operations
  to minimize LLM context overhead while keeping permissions granular.
- **An integrated A2A agent** — a Pydantic-AI graph agent (console script
  `listmonk-agent`) with an optional web interface, wired to the MCP server.

The connector remains inactive when credentials are absent, so it is safe to install
ahead of provisioning a Listmonk instance.

## Explore the documentation

<div class="grid cards" markdown>

- :material-rocket-start: **[Installation](installation.md)** — pip, source, extras, and the prebuilt Docker image.
- :material-server-network: **[Deployment](deployment.md)** — run the MCP and agent servers, Docker Compose, Caddy + Technitium.
- :material-console: **[Usage](usage.md)** — the MCP tools, the `ListmonkAPI` client, and the agent CLI.
- :material-database-cog: **[Backing Platform](platform.md)** — deploy Listmonk with Docker.
- :material-sitemap: **[Overview](overview.md)** — API structure, tool reference, and quick start.
- :material-tag-multiple: **[Concepts](concepts.md)** — the `CONCEPT:LM-*` registry.

</div>

## Quick start

```bash
pip install "listmonk-api[all]"
listmonk-mcp                     # stdio MCP server (default transport)
```

Connect it to a Listmonk instance:

```bash
export LISTMONK_URL=https://listmonk.yourdomain.com
export LISTMONK_TOKEN=your-bearer-token
listmonk-mcp --transport streamable-http --host 0.0.0.0 --port 8000
```

See **[Installation](installation.md)** and **[Deployment](deployment.md)** for the
full matrix (PyPI extras, Docker image, all transports, agent server, reverse proxy, DNS).

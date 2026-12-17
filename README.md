# Listmonk

[Pages](https://knuckles-team.github.io/listmonk-api/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=listmonk-api) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/listmonk-api)](https://pypi.org/project/listmonk-api/) [![License](https://img.shields.io/pypi/l/listmonk-api)](LICENSE) [![CI](https://github.com/Knuckles-Team/listmonk-api/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/listmonk-api/actions/workflows/connector.yml)

Manage a Listmonk newsletter server: subscribers, lists, campaigns, templates and media, and send single transactional emails.

## What you can ask

- How many subscribers are on the weekly newsletter list?
- Show me the open and click statistics of my last campaign.
- Add jane@example.com as a subscriber and put her on the customers list.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Listmonk tools")`. Arbora serves this connector as the fleet server `listmonk-api`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `listmonk-api`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install listmonk-api
LISTMONK_URL=https://listmonk.example.com LISTMONK_USERNAME=api-user LISTMONK_TOKEN=your-api-token listmonk-api --transport stdio
```

## Example

Returns your mailing lists with their subscriber counts; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "listmonk-api",
        "tool": "listmonk_get_lists",
        "arguments": {},
    },
)
```

## Tools by purpose

29 tools; 15 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Subscribers | Find and read subscribers, create one, and list the subscribers of a list. | `listmonk_create_subscriber` |
| Subscriber import | Import subscribers in bulk, follow the import and its logs, and clear a finished import. | `listmonk_delete_subscriber_import`, `listmonk_import_subscribers` |
| Lists | List, read, create and edit mailing lists. | `listmonk_create_list`, `listmonk_edit_list` |
| Campaigns | List, read, create and delete campaigns, preview them, read their statistics and start, pause or cancel them. | `listmonk_create_campaign`, `listmonk_delete_campaign`, `listmonk_set_campaign_status` |
| Templates | List, read and preview templates, choose the default one and delete one. | `listmonk_delete_template`, `listmonk_set_default_template` |
| Media | Upload, read and delete media files used in campaigns. | `listmonk_delete_media`, `listmonk_upload_media` |
| Transactional email | Send one email to one subscriber from a template. | `listmonk_transactional_message` |
| Knowledge graph | Load Listmonk records into the knowledge graph as typed nodes. | `listmonk_ingest` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `LISTMONK_URL` | yes | The address of your Listmonk server. |
| `LISTMONK_USERNAME` | yes | The API user the connector signs in as. |
| `LISTMONK_TOKEN` | yes | The access token of that API user. |
| `LISTMONK_TLS_PROFILE` | no | Name of a TLS profile to use for servers with a private certificate authority. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).

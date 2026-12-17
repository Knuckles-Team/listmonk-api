"""The connector declares only what it serves (CONN-LISTMONK-API-CONNECTOR-CONTENT-R008)."""

from __future__ import annotations

import anyio
import pytest
from fastmcp import Client
from scion_sdk.connector._serve import build_server
from scion_sdk.manifest.connector_declaration import declaration_problems

from listmonk_api.connector_declaration import DECLARATION

pytestmark = pytest.mark.spec("CONN-LISTMONK-API-CONNECTOR-CONTENT-R008")


def test_the_declaration_names_only_what_the_connector_serves() -> None:
    async def served() -> dict[str, list[str]]:
        _, mcp = build_server("listmonk_api", command_args=["--transport", "stdio"])
        async with Client(mcp) as client:
            tools = await client.list_tools()
        return {t.name: sorted(t.input_schema.get("properties", {})) for t in tools}

    assert declaration_problems(DECLARATION, anyio.run(served)) == ()

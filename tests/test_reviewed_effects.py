"""CONN-LISTMONK-API-R011 and R012: the effect of every served tool, reviewed one by one."""

from __future__ import annotations

import asyncio
from typing import Any
from unittest.mock import MagicMock

import pytest
from fastmcp.tools import Tool
from scion_sdk.connector import build_server

from listmonk_api.api_client import ListmonkAPI
from listmonk_api.connector_contracts import EFFECTS

#: Each entry was read in the client method: a read sends only GET, ``write`` changes only the
#: graph, and every other tool changes listmonk, so it is destructive.
REVIEWED = {
    "listmonk_cancel_campaign": "destructive",
    "listmonk_create_campaign": "destructive",
    "listmonk_create_list": "destructive",
    "listmonk_create_subscriber": "destructive",
    "listmonk_delete_campaign": "destructive",
    "listmonk_delete_media": "destructive",
    "listmonk_delete_subscriber_import": "destructive",
    "listmonk_delete_template": "destructive",
    "listmonk_edit_list": "destructive",
    "listmonk_get_campaign": "read",
    "listmonk_get_campaign_preview": "read",
    "listmonk_get_campaign_stats": "read",
    "listmonk_get_campaigns": "read",
    "listmonk_get_list": "read",
    "listmonk_get_lists": "read",
    "listmonk_get_media": "read",
    "listmonk_get_subscriber": "read",
    "listmonk_get_subscriber_import_logs": "read",
    "listmonk_get_subscriber_import_status": "read",
    "listmonk_get_subscribers": "read",
    "listmonk_get_subscribers_from_list": "read",
    "listmonk_get_template": "read",
    "listmonk_get_template_preview": "read",
    "listmonk_get_templates": "read",
    "listmonk_import_subscribers": "destructive",
    "listmonk_ingest": "write",
    "listmonk_pause_campaign": "destructive",
    "listmonk_set_default_template": "destructive",
    "listmonk_start_campaign": "destructive",
    "listmonk_transactional_message": "destructive",
    "listmonk_upload_media": "destructive",
}
HINTS = {"read": (True, False), "write": (False, False), "destructive": (False, True)}


def served() -> dict[str, Tool]:
    server = build_server("listmonk_api", command_args=[])[1]
    return {tool.name: tool for tool in asyncio.run(server.list_tools())}


@pytest.mark.spec("CONN-LISTMONK-API-R011")
def test_every_served_tool_has_its_reviewed_effect() -> None:
    """A new, renamed or changed tool fails here until somebody has read its code."""
    tools = served()
    hints = {
        name: (tool.annotations.read_only_hint, tool.annotations.destructive_hint)
        for name, tool in tools.items()
    }
    assert hints == {name: HINTS[effect] for name, effect in REVIEWED.items()}
    assert {name: REVIEWED[name] for name in EFFECTS} == EFFECTS
    asks = {
        name
        for name, tool in tools.items()
        if "confirm" in tool.parameters["properties"]
    }
    assert asks == {
        name for name, effect in REVIEWED.items() if effect == "destructive"
    }


@pytest.mark.spec("CONN-LISTMONK-API-R012")
def test_a_stop_tool_takes_no_argument_that_could_start_a_mailing() -> None:
    tools = served()
    assert "listmonk_set_campaign_status" not in tools
    for name in ("listmonk_pause_campaign", "listmonk_cancel_campaign"):
        assert set(tools[name].parameters["properties"]) == {"campaign_id", "confirm"}
    assert set(tools["listmonk_start_campaign"].parameters["properties"]) == {
        "at_send_time",
        "campaign_id",
        "confirm",
    }


@pytest.mark.spec("CONN-LISTMONK-API-R012")
@pytest.mark.parametrize(
    ("method", "arguments", "status"),
    [
        ("start_campaign", {}, "running"),
        ("start_campaign", {"at_send_time": True}, "scheduled"),
        ("pause_campaign", {}, "paused"),
        ("cancel_campaign", {}, "cancelled"),
    ],
)
def test_each_tool_sends_exactly_its_own_status(
    method: str, arguments: dict[str, Any], status: str
) -> None:
    client = object.__new__(ListmonkAPI)
    client.put = MagicMock()
    getattr(client, method)(7, **arguments)
    client.put.assert_called_once_with("/campaigns/7/status", json={"status": status})

"""CONN-LISTMONK-API-R006: the listmonk-campaign-manager prompt is a complete, served agent that gates its changes."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from scion_sdk.connector import build_server
from scion_sdk.surface_contracts import load_surface, prompt_agent_findings
from scion_sdk.testing.surface_check import served_surface, surface_check

pytestmark = pytest.mark.spec("CONN-LISTMONK-API-R006")

PACKAGE = "listmonk_api"
PROMPT = "listmonk-campaign-manager"
DOCUMENT = Path(__file__).resolve().parents[1] / "listmonk_api" / "prompts" / f"{PROMPT}.json"
GATED = ('listmonk_set_campaign_status',)
APPROVAL_WORDS = ('exact campaign id, audience and time',)
NEVER_WORDS = ("without the person's approval", 'subscriber addresses', 'estimated count')


def _document() -> dict:
    return json.loads(DOCUMENT.read_text(encoding="utf-8"))


def _surface():
    mcp = build_server(PACKAGE, command_args=[])[1]
    return mcp, served_surface(mcp)


def test_the_prompt_is_served_and_the_surface_has_no_gap() -> None:
    _, surface = _surface()
    assert PROMPT in surface.prompts
    assert surface_check(PACKAGE) == []


def test_every_named_tool_is_served_and_used_by_a_contract() -> None:
    mcp, surface = _surface()
    declaration = load_surface(PACKAGE, connector=mcp.name)
    findings = prompt_agent_findings(_document(), declaration, surface.tools, surface.skills, name=PROMPT)
    assert findings == []


def test_every_gated_tool_needs_approval_and_the_never_rules_hold() -> None:
    agent = _document()["agent"]
    approval = " ".join(agent["guardrails"]["approval_required"]).lower()
    for tool in GATED:
        assert tool in agent["tools"], tool
        assert tool in approval or tool.split("_", 1)[-1].replace("_", " ") in approval, tool
    for word in APPROVAL_WORDS:
        assert word.lower() in approval, word
    never = " ".join(agent["guardrails"]["never"]).lower()
    for word in NEVER_WORDS:
        assert word.lower() in never, word


def test_a_prompt_naming_an_unserved_tool_is_refused() -> None:
    mcp, surface = _surface()
    declaration = load_surface(PACKAGE, connector=mcp.name)
    document = _document()
    document["agent"]["tools"] = [*document["agent"]["tools"], "listmonk_not_a_served_tool"]
    findings = prompt_agent_findings(document, declaration, surface.tools, surface.skills, name=PROMPT)
    assert any("not_a_served_tool" in finding for finding in findings)

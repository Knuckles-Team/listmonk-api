"""Campaigns reference the incident timeline link (CONN-LISTMONK-API-CONNECTOR-CONTENT-R004)."""

from __future__ import annotations

from types import SimpleNamespace

import pytest
from link_sync_support import served_edges, sync_records
from scion_sdk.ingest import load_declaration
from scion_sdk.links.contracts import declaration_problem

from listmonk_api.link_keys import incident_keys, with_link_keys
from listmonk_api.mcp_server import _dispatch_campaign_action

SOURCE = "listmonk-campaigns"
ROW = "CONN-LISTMONK-API-CONNECTOR-CONTENT-R004"
CAMPAIGN = {
    "id": 7,
    "name": "Status update inc0012345",
    "tags": ["outage", " INC0012345 "],
    "lists": [{"id": 1, "name": "Change CHG0030001 watchers"}],
}


@pytest.mark.spec(ROW)
def test_the_campaign_source_declares_one_reference_edge_the_contract_accepts() -> None:
    source = load_declaration("listmonk_api").source(SOURCE)
    (edge,) = source.edges
    assert (edge.contract, edge.role, edge.relationship, edge.target_field) == (
        "incident-timeline-link",
        "reference",
        "timelineOf",
        "incidentKeys",
    )
    assert (
        declaration_problem(
            edge.contract, edge.role, source.record_type, edge.relationship
        )
        is None
    )


@pytest.mark.spec(ROW)
def test_only_texts_that_hold_an_incident_number_become_incident_keys() -> None:
    assert incident_keys(CAMPAIGN) == [
        "Status update inc0012345",
        " INC0012345 ",
        "Change CHG0030001 watchers",
    ]
    plain = {"id": 8, "name": "Newsletter", "tags": ["monthly"], "lists": []}
    assert with_link_keys(plain) == plain


@pytest.mark.spec(ROW)
def test_the_campaign_tool_returns_the_incident_keys() -> None:
    client = SimpleNamespace(get_campaigns=lambda **_kw: [CAMPAIGN])
    (record,) = _dispatch_campaign_action("get_campaigns", client, {})["results"]
    assert record["incidentKeys"] == incident_keys(CAMPAIGN)


@pytest.mark.spec(ROW)
async def test_a_campaign_references_the_shared_incident_and_change_key_nodes() -> None:
    report, entities, relationships = await sync_records(
        "listmonk_api", SOURCE, [with_link_keys(CAMPAIGN)]
    )
    assert report.state == "completed" and report.link_refusals == 0
    incident = "linkkey:incident-timeline-link:incident:INC0012345"
    change = "linkkey:incident-timeline-link:change:CHG0030001"
    assert {(r.source.id, r.relationship, r.target) for r in relationships} == {
        ("7", "timelineOf", incident),
        ("7", "timelineOf", change),
    }
    assert {e.id for e in entities if e.node_type == "LinkKey"} == {incident, change}


@pytest.mark.spec(ROW)
async def test_a_text_with_no_incident_number_refuses_its_edge_not_the_run() -> None:
    record = {"id": 9, "name": "Weekly digest", "incidentKeys": ["no number here"]}
    ok = with_link_keys(CAMPAIGN)
    report, _entities, relationships = await sync_records(
        "listmonk_api", SOURCE, [record, ok]
    )
    assert report.state == "completed" and report.submitted == 2
    assert report.link_refusals == 1
    (sample,) = report.link_refusal_samples
    assert (sample.record_id, sample.code, sample.contract) == (
        "9",
        "LINK_KEY_INVALID",
        "incident-timeline-link",
    )
    assert {r.source.id for r in relationships} == {"7"}


@pytest.mark.spec("CONN-LISTMONK-API-CONNECTOR-CONTENT-R004")
async def test_the_served_resources_declaration_carries_the_edges() -> None:
    edges = await served_edges("listmonk_api", "listmonk-campaigns")
    assert {(e.contract, e.role, e.relationship) for e in edges} == {
        ("incident-timeline-link", "reference", "timelineOf")
    }

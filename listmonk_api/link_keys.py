"""The incident keys a campaign record carries for the incident timeline link.

A campaign belongs to an incident's timeline when its name, one of its tags or
one of its list names carries the incident (or change) number. The contract
reads the number out of the text and normalizes it; this module only collects
the candidate texts that hold one, so a campaign with no incident adds no
refusals to the sync report.
"""

from __future__ import annotations

from typing import Any

from scion_sdk.links import LinkContractError, get_contract, normalize_key

CONTRACT = "incident-timeline-link"
INCIDENT_KEYS_FIELD = "incidentKeys"


def _texts(record: dict[str, Any]) -> list[str]:
    """The campaign name, its tags and the names of its lists, in that order."""
    texts: list[Any] = [record.get("name"), *(record.get("tags") or [])]
    texts.extend(
        entry.get("name")
        for entry in record.get("lists") or []
        if isinstance(entry, dict)
    )
    return [text for text in texts if isinstance(text, str) and text.strip()]


def incident_keys(record: dict[str, Any]) -> list[str]:
    """The texts of ``record`` that hold an incident or change number, once each."""
    contract = get_contract(CONTRACT)
    found: list[str] = []
    for text in _texts(record):
        try:
            normalize_key(contract, text)
        except LinkContractError:
            continue
        if text not in found:
            found.append(text)
    return found


def with_link_keys(record: dict[str, Any]) -> dict[str, Any]:
    """``record`` plus its incident texts; a record with none is unchanged."""
    keys = incident_keys(record)
    return {**record, INCIDENT_KEYS_FIELD: keys} if keys else record

"""What Listmonk provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
)

from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Manage a Listmonk newsletter server: subscribers, lists, campaigns, templates and media, "
        "and send single transactional emails."
    ),
    asks=(
        "How many subscribers are on the weekly newsletter list?",
        "Show me the open and click statistics of my last campaign.",
        "Add jane@example.com as a subscriber and put her on the customers list.",
    ),
    example=ProfileExample(
        tool="listmonk_get_lists",
        arguments={},
        text="Returns your mailing lists with their subscriber counts; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Subscribers",
            can_do="Find and read subscribers, create one, and list the subscribers of a list.",
            tools=("listmonk_get_subscriber", "listmonk_get_subscribers", "listmonk_get_subscribers_from_list", "listmonk_create_subscriber"),
        ),
        ProfilePurpose(
            purpose="Subscriber import",
            can_do="Import subscribers in bulk, follow the import and its logs, and clear a finished import.",
            tools=("listmonk_import_subscribers", "listmonk_get_subscriber_import_*", "listmonk_delete_subscriber_import"),
        ),
        ProfilePurpose(
            purpose="Lists",
            can_do="List, read, create and edit mailing lists.",
            tools=("listmonk_get_list", "listmonk_get_lists", "listmonk_create_list", "listmonk_edit_list"),
        ),
        ProfilePurpose(
            purpose="Campaigns",
            can_do="List, read, create and delete campaigns, preview them, read their statistics and start, pause or cancel them.",
            tools=(
                "listmonk_get_campaign",
                "listmonk_get_campaigns",
                "listmonk_get_campaign_preview",
                "listmonk_get_campaign_stats",
                "listmonk_create_campaign",
                "listmonk_set_campaign_status",
                "listmonk_delete_campaign",
            ),
        ),
        ProfilePurpose(
            purpose="Templates",
            can_do="List, read and preview templates, choose the default one and delete one.",
            tools=("listmonk_get_template", "listmonk_get_templates", "listmonk_get_template_preview", "listmonk_set_default_template", "listmonk_delete_template"),
        ),
        ProfilePurpose(
            purpose="Media",
            can_do="Upload, read and delete media files used in campaigns.",
            tools=("listmonk_get_media", "listmonk_upload_media", "listmonk_delete_media"),
        ),
        ProfilePurpose(
            purpose="Transactional email",
            can_do="Send one email to one subscriber from a template.",
            tools=("listmonk_transactional_message",),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load Listmonk records into the knowledge graph as typed nodes.",
            tools=("listmonk_ingest",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="LISTMONK_URL",
            required=True,
            meaning="The address of your Listmonk server.",
            example="https://listmonk.example.com",
        ),
        ProfileSetting(
            name="LISTMONK_USERNAME",
            required=True,
            meaning="The API user the connector signs in as.",
            example="api-user",
        ),
        ProfileSetting(
            name="LISTMONK_TOKEN",
            required=True,
            meaning="The access token of that API user.",
            example="your-api-token",
        ),
        ProfileSetting(
            name="LISTMONK_TLS_PROFILE",
            required=False,
            meaning="Name of a TLS profile to use for servers with a private certificate authority.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration(
    title="Listmonk",
    capabilities=(
        CapabilityClaim(id="email", tool="listmonk_get_campaign"),
    ),
    profile=PROFILE,
)

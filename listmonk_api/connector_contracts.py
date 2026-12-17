"""Surface contracts: tool use, links, data locations and business roles.

Drafted by ``python -m scion_sdk.testing.surface_draft complete``; edit freely.
"""

from scion_sdk.surface_contracts import (
    BusinessRole,
    DataLocation,
    Refusal,
    SurfaceLink,
    ToolStep,
    ToolUseContract,
)

CONTRACTS = (
    ToolUseContract(
        task="listmonk-create-campaign",
        steps=(
            ToolStep(
                tool="listmonk_create_campaign",
                params=("data",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-create-list",
        steps=(
            ToolStep(
                tool="listmonk_create_list",
                params=("data",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-create-subscriber",
        steps=(
            ToolStep(
                tool="listmonk_create_subscriber",
                params=("data",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-delete-campaign",
        steps=(
            ToolStep(
                tool="listmonk_delete_campaign",
                params=(
                    "campaign_id",
                    "confirm",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the caller has not confirmed the destructive call",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-delete-media",
        steps=(
            ToolStep(
                tool="listmonk_delete_media",
                params=(
                    "confirm",
                    "media_id",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the caller has not confirmed the destructive call",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-delete-subscriber-import",
        steps=(
            ToolStep(
                tool="listmonk_delete_subscriber_import",
                params=("confirm",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the caller has not confirmed the destructive call",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-delete-template",
        steps=(
            ToolStep(
                tool="listmonk_delete_template",
                params=(
                    "confirm",
                    "template_id",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the caller has not confirmed the destructive call",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-edit-list",
        steps=(
            ToolStep(
                tool="listmonk_edit_list",
                params=(
                    "data",
                    "list_id",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-campaign",
        steps=(
            ToolStep(
                tool="listmonk_get_campaign",
                params=("campaign_id",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-campaign-preview",
        steps=(
            ToolStep(
                tool="listmonk_get_campaign_preview",
                params=("campaign_id",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-campaign-stats",
        steps=(
            ToolStep(
                tool="listmonk_get_campaign_stats",
                params=("campaign_id",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-campaigns",
        steps=(
            ToolStep(
                tool="listmonk_get_campaigns",
                params=(
                    "max_pages",
                    "order",
                    "order_by",
                    "per_page",
                    "query",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-list",
        steps=(
            ToolStep(
                tool="listmonk_get_list",
                params=("list_id",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-lists",
        steps=(
            ToolStep(
                tool="listmonk_get_lists",
                params=(
                    "max_pages",
                    "order",
                    "order_by",
                    "per_page",
                    "query",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-media",
        steps=(
            ToolStep(
                tool="listmonk_get_media",
                params=("media_id",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-subscriber",
        steps=(
            ToolStep(
                tool="listmonk_get_subscriber",
                params=("subscriber_id",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-subscriber-import-logs",
        steps=(
            ToolStep(
                tool="listmonk_get_subscriber_import_logs",
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-subscriber-import-status",
        steps=(
            ToolStep(
                tool="listmonk_get_subscriber_import_status",
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-subscribers",
        steps=(
            ToolStep(
                tool="listmonk_get_subscribers",
                params=(
                    "list_id",
                    "max_pages",
                    "per_page",
                    "query",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-subscribers-from-list",
        steps=(
            ToolStep(
                tool="listmonk_get_subscribers_from_list",
                params=("list_id",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-template",
        steps=(
            ToolStep(
                tool="listmonk_get_template",
                params=("template_id",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-template-preview",
        steps=(
            ToolStep(
                tool="listmonk_get_template_preview",
                params=("template_id",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-get-templates",
        steps=(
            ToolStep(
                tool="listmonk_get_templates",
                params=(
                    "max_pages",
                    "per_page",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-import-subscribers",
        steps=(
            ToolStep(
                tool="listmonk_import_subscribers",
                params=("data",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-ingest",
        steps=(
            ToolStep(
                tool="listmonk_ingest",
                params=(
                    "entity",
                    "params_json",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-set-campaign-status",
        steps=(
            ToolStep(
                tool="listmonk_set_campaign_status",
                params=(
                    "campaign_id",
                    "data",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-set-default-template",
        steps=(
            ToolStep(
                tool="listmonk_set_default_template",
                params=("template_id",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-transactional-message",
        steps=(
            ToolStep(
                tool="listmonk_transactional_message",
                params=("data",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="listmonk-upload-media",
        steps=(
            ToolStep(
                tool="listmonk_upload_media",
                params=("data",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                ),
            ),
        ),
    ),
)

LINKS = (
    SurfaceLink(
        task="listmonk-mcp-operator",
        tools=(
            "listmonk_create_campaign",
            "listmonk_create_list",
            "listmonk_create_subscriber",
            "listmonk_delete_campaign",
            "listmonk_delete_media",
            "listmonk_delete_subscriber_import",
            "listmonk_delete_template",
            "listmonk_edit_list",
            "listmonk_get_campaign",
            "listmonk_get_campaign_preview",
            "listmonk_get_campaign_stats",
            "listmonk_get_campaigns",
            "listmonk_get_list",
            "listmonk_get_lists",
            "listmonk_get_media",
            "listmonk_get_subscriber",
            "listmonk_get_subscriber_import_logs",
            "listmonk_get_subscriber_import_status",
            "listmonk_get_subscribers",
            "listmonk_get_subscribers_from_list",
            "listmonk_get_template",
            "listmonk_get_template_preview",
            "listmonk_get_templates",
            "listmonk_import_subscribers",
            "listmonk_ingest",
            "listmonk_set_campaign_status",
            "listmonk_set_default_template",
            "listmonk_transactional_message",
            "listmonk_upload_media",
        ),
        prompts=(
            "listmonk-mcp-operator",
            "create_campaign_prompt",
            "send_transactional_message_prompt",
        ),
    ),
    SurfaceLink(
        task="listmonk-campaign-manager",
        tools=(
            "listmonk_get_lists",
            "listmonk_get_list",
            "listmonk_get_templates",
            "listmonk_get_template_preview",
            "listmonk_get_campaigns",
            "listmonk_get_campaign",
            "listmonk_create_campaign",
            "listmonk_get_campaign_preview",
            "listmonk_set_campaign_status",
            "listmonk_get_campaign_stats",
        ),
        prompts=("listmonk-campaign-manager",),
    ),
    SurfaceLink(
        task="listmonk-api-development",
        tools=(
            "listmonk_create_campaign",
            "listmonk_create_list",
            "listmonk_create_subscriber",
            "listmonk_delete_campaign",
            "listmonk_delete_media",
            "listmonk_delete_subscriber_import",
            "listmonk_delete_template",
            "listmonk_edit_list",
            "listmonk_get_campaign",
            "listmonk_get_campaign_preview",
            "listmonk_get_campaign_stats",
            "listmonk_get_campaigns",
            "listmonk_get_list",
            "listmonk_get_lists",
            "listmonk_get_media",
            "listmonk_get_subscriber",
            "listmonk_get_subscriber_import_logs",
            "listmonk_get_subscriber_import_status",
            "listmonk_get_subscribers",
            "listmonk_get_subscribers_from_list",
            "listmonk_get_template",
            "listmonk_get_template_preview",
            "listmonk_get_templates",
            "listmonk_import_subscribers",
            "listmonk_ingest",
            "listmonk_set_campaign_status",
            "listmonk_set_default_template",
            "listmonk_transactional_message",
            "listmonk_upload_media",
        ),
        skills=("listmonk-api-development",),
    ),
    SurfaceLink(
        task="listmonk-api-operations",
        tools=(
            "listmonk_create_campaign",
            "listmonk_create_list",
            "listmonk_create_subscriber",
            "listmonk_delete_campaign",
            "listmonk_delete_media",
            "listmonk_delete_subscriber_import",
            "listmonk_delete_template",
            "listmonk_edit_list",
            "listmonk_get_campaign",
            "listmonk_get_campaign_preview",
            "listmonk_get_campaign_stats",
            "listmonk_get_campaigns",
            "listmonk_get_list",
            "listmonk_get_lists",
            "listmonk_get_media",
            "listmonk_get_subscriber",
            "listmonk_get_subscriber_import_logs",
            "listmonk_get_subscriber_import_status",
            "listmonk_get_subscribers",
            "listmonk_get_subscribers_from_list",
            "listmonk_get_template",
            "listmonk_get_template_preview",
            "listmonk_get_templates",
            "listmonk_import_subscribers",
            "listmonk_ingest",
            "listmonk_set_campaign_status",
            "listmonk_set_default_template",
            "listmonk_transactional_message",
            "listmonk_upload_media",
        ),
        skills=("listmonk-api-operations",),
    ),
    SurfaceLink(
        task="listmonk-campaign-management",
        tools=("listmonk_ingest",),
        skills=("listmonk-campaign-management",),
    ),
    SurfaceLink(
        task="listmonk-subscriber-lists",
        tools=("listmonk_ingest",),
        skills=("listmonk-subscriber-lists",),
    ),
    SurfaceLink(
        task="listmonk-transactional-messaging",
        tools=("listmonk_ingest",),
        skills=("listmonk-transactional-messaging",),
    ),
)

LOCATIONS = (
    DataLocation(
        name="listmonk-campaigns",
        holds=("Campaign",),
        instance="LISTMONK_URL",
        read_tool="listmonk_get_campaigns",
    ),
)

ROLES = (
    BusinessRole(
        name="campaign manager",
        tasks=(
            "listmonk-get-lists",
            "listmonk-get-list",
            "listmonk-get-templates",
            "listmonk-get-template-preview",
            "listmonk-get-campaigns",
            "listmonk-get-campaign",
            "listmonk-create-campaign",
            "listmonk-get-campaign-preview",
            "listmonk-set-campaign-status",
            "listmonk-get-campaign-stats",
        ),
    ),
)

#: What each hand-written tool does: read, write (adds or edits, recoverable) or destructive
#: (overwrites, deletes, sends, runs code or changes access); served as the tool's annotations.
EFFECTS = {
    "listmonk_create_campaign": "write",
    "listmonk_create_list": "write",
    "listmonk_create_subscriber": "write",
    "listmonk_edit_list": "write",
    "listmonk_import_subscribers": "write",
    "listmonk_ingest": "write",
    "listmonk_set_campaign_status": "destructive",
    "listmonk_set_default_template": "write",
    "listmonk_transactional_message": "destructive",
    "listmonk_upload_media": "write",
}

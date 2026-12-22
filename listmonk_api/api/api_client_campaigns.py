from scion_sdk.mcp.destructive import destructive_operation

from listmonk_api.api.api_client_base import BaseApiClient, PaginationRequest
from listmonk_api.models import CampaignCreateRequest


class ListmonkAPI(BaseApiClient):
    def get_campaigns(
        self,
        query: dict | None = None,
        order_by: str | None = None,
        order: str | None = None,
        max_pages: int = 0,
        per_page: int = 100,
    ):
        return self._paginate_results(
            PaginationRequest(
                endpoint="/campaigns",
                per_page=per_page,
                max_pages=max_pages,
                order_by=order_by,
                order=order,
                valid_order_by=("name", "status", "created_at", "updated_at"),
                data=query or None,
            )
        )

    def get_campaign(self, campaign_id: int):
        return self.get(f"/campaigns/{campaign_id}").json()

    def get_campaign_preview(self, campaign_id: int):
        return self.get(f"/campaigns/{campaign_id}/preview").json()

    def get_campaign_stats(self, campaign_id: int):
        return self.get(f"/campaigns/{campaign_id}/running/stats").json()

    @destructive_operation
    def create_campaign(self, data: CampaignCreateRequest):
        # BUG FIX 2 & 3: Included attachments in data model and mapped send_type to type via pydantic alias (by_alias=True)
        return self.post(
            "/campaigns", json=data.model_dump(by_alias=True, exclude_none=True)
        ).json()

    def _set_campaign_status(self, campaign_id: int, status: str):
        return self.put(
            f"/campaigns/{campaign_id}/status", json={"status": status}
        ).json()

    @destructive_operation
    def start_campaign(self, campaign_id: int, at_send_time: bool = False):
        """Start the mailing now, or schedule it for the send time of the campaign.

        The recipients get the mail. ``at_send_time`` schedules the campaign for the
        ``send_at`` time that it was created with.
        """
        return self._set_campaign_status(
            campaign_id, "scheduled" if at_send_time else "running"
        )

    @destructive_operation
    def pause_campaign(self, campaign_id: int):
        """Pause a running mailing. It sends nothing more until it is started again."""
        return self._set_campaign_status(campaign_id, "paused")

    @destructive_operation
    def cancel_campaign(self, campaign_id: int):
        """Cancel a mailing for good. It sends nothing more."""
        return self._set_campaign_status(campaign_id, "cancelled")

    @destructive_operation
    def delete_campaign(self, campaign_id: int):
        return self.delete(f"/campaigns/{campaign_id}").json()

    # ------------------------------------------------------------------------------------------------------------------
    # Media API
    # ------------------------------------------------------------------------------------------------------------------

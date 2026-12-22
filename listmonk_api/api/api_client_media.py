from scion_sdk.mcp.destructive import destructive_operation

from listmonk_api.api.api_client_base import BaseApiClient
from listmonk_api.models import (
    MediaUploadRequest,
)


class ListmonkAPI(BaseApiClient):
    def get_media(self, media_id: int):
        return self.get("/media").json()

    @destructive_operation
    def upload_media(self, data: MediaUploadRequest):
        return self.post("/media", json=data.model_dump(exclude_none=True)).json()

    @destructive_operation
    def delete_media(self, media_id: int):
        return self.delete(f"/media/{media_id}").json()

    # ------------------------------------------------------------------------------------------------------------------
    # Templates API
    # ------------------------------------------------------------------------------------------------------------------

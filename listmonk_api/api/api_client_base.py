from dataclasses import dataclass, field
from typing import Any

import requests
from scion_sdk.tls.profile import ResolvedTLSProfile
from scion_sdk.tls.resolve import resolve_tls_profile


@dataclass(frozen=True)
class PaginationRequest:
    """Parameters for one :meth:`BaseApiClient._paginate_results` call."""

    endpoint: str
    per_page: int
    max_pages: int
    extra_filter: str = ""
    order_by: str | None = None
    order: str | None = None
    valid_order_by: tuple = field(default_factory=tuple)
    data: dict | None = None


def _flatten_page_results(response_json: Any) -> list:
    """Normalize one paginated-list response page into a flat list of records.

    Handles the three shapes Listmonk's list endpoints return: a
    ``{"data": {"results": [...]}}`` envelope, a bare list, or any other
    JSON value (kept as a single-item result).
    """
    if isinstance(response_json, dict) and "data" in response_json:
        return list(response_json["data"].get("results", []))
    if isinstance(response_json, list):
        return list(response_json)
    return [response_json]


def build_authorization(token: str, username: str | None = None) -> str:
    """Return the listmonk API-user header value: ``token <user>:<token>``.

    listmonk rejects ``Bearer``. A ``token`` that already reads ``user:token``
    is used as given; otherwise ``username`` is prepended.
    """
    if ":" in token or not username:
        return f"token {token}"
    return f"token {username}:{token}"


def mask_token(token: str) -> str:
    """Return a masked version of the token for logging/safe display.

    Shows first and last 4 characters only.
    """
    if len(token) <= 8:
        return "***"
    return token[:4] + "..." + token[-4:]


class BaseApiClient:
    DEFAULT_TIMEOUT_SECONDS = 30

    def __init__(
        self,
        url: str,
        token: str,
        tls_profile: ResolvedTLSProfile | None = None,
        username: str | None = None,
        timeout: float = DEFAULT_TIMEOUT_SECONDS,
    ):
        self.base_url = url
        self._timeout = timeout
        self._session = requests.Session()
        self.tls_profile = tls_profile or resolve_tls_profile("listmonk")
        self.tls_profile.configure_requests_session(self._session)
        self._session.headers.update(
            {
                "Authorization": build_authorization(token, username),
                "Content-Type": "application/json",
            }
        )

    def _build_url(self, endpoint: str) -> str:
        return self.base_url.rstrip("/") + "/" + endpoint.lstrip("/")

    def _request_with_timeout(self, method: str, url: str, **kwargs):
        kwargs.setdefault("timeout", self._timeout)
        response = getattr(self._session, method)(url, **kwargs)
        response.raise_for_status()
        return response

    def get(self, endpoint: str, **kwargs):
        return self._request_with_timeout("get", self._build_url(endpoint), **kwargs)

    def post(self, endpoint: str, **kwargs):
        return self._request_with_timeout("post", self._build_url(endpoint), **kwargs)

    def put(self, endpoint: str, **kwargs):
        return self._request_with_timeout("put", self._build_url(endpoint), **kwargs)

    def delete(self, endpoint: str, **kwargs):
        return self._request_with_timeout("delete", self._build_url(endpoint), **kwargs)

    def _paginate_results(self, request: PaginationRequest) -> list:
        """Fetch every page of a Listmonk list endpoint and flatten the results.

        Shared by ``get_campaigns``/``get_lists``/``get_subscribers``: fetches
        page 1 to read ``X-Total-Pages``, builds
        ``?per_page=<n><extra_filter><&order_by=...><&order=...>&page=<i>``,
        and flattens each page via :func:`_flatten_page_results`.
        """
        endpoint = request.endpoint
        per_page = request.per_page
        response = self.get(f"{endpoint}?per_page={per_page}")
        total_pages = int(response.headers.get("X-Total-Pages", 1))

        filter_str = f"?per_page={per_page}{request.extra_filter}"
        if request.order_by and request.order_by in request.valid_order_by:
            filter_str += f"&order_by={request.order_by}"
        if request.order and request.order.upper() in ("ASC", "DESC"):
            filter_str += f"&order={request.order}"

        max_pages = request.max_pages
        if max_pages == 0 or max_pages > total_pages:
            max_pages = total_pages

        results: list = []
        for page in range(1, max_pages + 1):
            response_page = self.get(
                f"{endpoint}{filter_str}&page={page}", json=request.data
            )
            results.extend(_flatten_page_results(response_page.json()))
        return results

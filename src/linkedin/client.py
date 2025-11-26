"""Async LinkedIn API client for data export."""

import os
from datetime import datetime, timedelta
from types import TracebackType
from typing import Self

import httpx

from .exceptions import APIError, AuthenticationError, RateLimitError
from .models import ChangeLogEntry, Connection, Invitation, Message


class LinkedInClient:
    """Async client for LinkedIn data export API.

    Usage:
        async with LinkedInClient() as client:
            connections = await client.get_connections()
            invitations = await client.get_invitations()

    Or manually:
        client = LinkedInClient()
        try:
            connections = await client.get_connections()
        finally:
            await client.close()
    """

    def __init__(
        self,
        auth_token: str | None = None,
        api_version: str = "202312",
        timeout: float = 30.0,
    ):
        """Initialize LinkedIn client.

        Args:
            auth_token: LinkedIn auth token. Falls back to LINKEDIN_AUTH_TOKEN env var.
            api_version: LinkedIn API version (default: 202312)
            timeout: Request timeout in seconds (default: 30)

        Raises:
            AuthenticationError: If no auth token provided and env var not set.
        """
        self.auth_token = auth_token or os.environ.get("LINKEDIN_AUTH_TOKEN")
        if not self.auth_token:
            raise AuthenticationError(
                "LinkedIn auth token required. "
                "Pass auth_token or set LINKEDIN_AUTH_TOKEN environment variable."
            )

        self.api_version = api_version
        self.base_url = "https://api.linkedin.com/rest"
        self._client = httpx.AsyncClient(
            base_url=self.base_url,
            headers={
                "LinkedIn-Version": api_version,
                "Authorization": f"Bearer {self.auth_token}",
                "Content-Type": "application/json",
            },
            timeout=timeout,
        )

    async def __aenter__(self) -> Self:
        """Enter async context manager."""
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        """Exit async context manager and close client."""
        await self.close()

    async def close(self) -> None:
        """Close the HTTP client."""
        await self._client.aclose()

    async def _request(
        self,
        method: str,
        endpoint: str,
        params: dict | None = None,
    ) -> dict:
        """Make an API request with error handling.

        Args:
            method: HTTP method (GET, POST)
            endpoint: API endpoint path
            params: Query parameters

        Returns:
            JSON response as dict

        Raises:
            AuthenticationError: On 401 response
            RateLimitError: On 429 response
            APIError: On other error responses
        """
        try:
            response = await self._client.request(method, endpoint, params=params)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            status_code = e.response.status_code
            if status_code == 401:
                raise AuthenticationError("Invalid or expired auth token") from e
            if status_code == 429:
                retry_after = e.response.headers.get("Retry-After")
                raise RateLimitError(
                    "Rate limit exceeded",
                    retry_after=int(retry_after) if retry_after else None,
                ) from e
            raise APIError(
                f"API error: {e.response.text}",
                status_code=status_code,
            ) from e

    async def _fetch_paginated(
        self,
        domain: str,
    ) -> list[dict]:
        """Fetch all pages of memberSnapshotData.

        Args:
            domain: Data domain (CONNECTIONS, INVITATIONS, INBOX)

        Returns:
            List of all snapshot data records
        """
        all_records: list[dict] = []
        start = 0

        while True:
            params = {"domain": domain, "q": "criteria", "start": start}
            data = await self._request("GET", "/memberSnapshotData", params=params)

            # Extract snapshot data from elements
            elements = data.get("elements", [])
            for element in elements:
                snapshot_data = element.get("snapshotData", [])
                all_records.extend(snapshot_data)

            # Check for next page
            links = data.get("paging", {}).get("links", [])
            has_next = any(link.get("rel") == "next" for link in links)

            if not has_next:
                break

            start += 1

        return all_records

    async def get_connections(self) -> list[Connection]:
        """Fetch all LinkedIn connections.

        Returns:
            List of Connection objects
        """
        records = await self._fetch_paginated("CONNECTIONS")
        return [Connection.model_validate(record) for record in records]

    async def get_invitations(self) -> list[Invitation]:
        """Fetch all LinkedIn invitations.

        Returns:
            List of Invitation objects (both sent and received)
        """
        records = await self._fetch_paginated("INVITATIONS")
        return [Invitation.model_validate(record) for record in records]

    async def get_outgoing_invitations(self) -> list[Invitation]:
        """Fetch only outgoing (sent) invitations.

        Returns:
            List of Invitation objects with direction=OUTGOING
        """
        invitations = await self.get_invitations()
        return [inv for inv in invitations if inv.direction == "OUTGOING"]

    async def get_inbox(self) -> list[Message]:
        """Fetch all inbox messages.

        Returns:
            List of Message objects
        """
        records = await self._fetch_paginated("INBOX")
        return [Message.model_validate(record) for record in records]

    async def get_changelog(
        self,
        start_time_ms: int | None = None,
        count: int = 100,
    ) -> list[ChangeLogEntry]:
        """Fetch changelog entries incrementally.

        Args:
            start_time_ms: Unix timestamp in milliseconds. If None, fetches last 28 days.
            count: Number of entries per page (default: 100, recommended by LinkedIn)

        Returns:
            List of ChangeLogEntry objects
        """
        # Default to last 28 days (max retention)
        if start_time_ms is None:
            days_ago_28 = datetime.now() - timedelta(days=28)
            start_time_ms = int(days_ago_28.timestamp() * 1000)

        all_entries: list[dict] = []
        start = 0

        while True:
            params = {
                "q": "memberAndApplication",
                "count": count,
                "startTime": start_time_ms,
                "start": start,
            }
            data = await self._request("GET", "/memberChangeLogs", params=params)

            elements = data.get("elements", [])
            if not elements:
                break

            all_entries.extend(elements)

            # Check pagination
            paging = data.get("paging", {})
            page_count = paging.get("count", 0)
            if page_count == 0:
                break

            start += page_count

        return [ChangeLogEntry.model_validate(entry) for entry in all_entries]

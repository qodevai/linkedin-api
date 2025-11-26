"""Pydantic models for LinkedIn API responses."""

from datetime import datetime
from typing import Generic, Literal, TypeVar

from pydantic import BaseModel, Field


class Connection(BaseModel):
    """A LinkedIn connection."""

    url: str = Field(alias="URL")
    first_name: str = Field(alias="First Name")
    last_name: str = Field(alias="Last Name")
    email: str | None = Field(default=None, alias="Email Address")
    company: str | None = Field(default=None, alias="Company")
    position: str | None = Field(default=None, alias="Position")
    connected_on: str = Field(alias="Connected On")

    model_config = {"populate_by_name": True}


class Invitation(BaseModel):
    """A LinkedIn invitation (sent or received)."""

    to: str = Field(alias="To")
    invitee_profile_url: str = Field(alias="inviteeProfileUrl")
    message: str | None = Field(default=None, alias="Message")
    direction: Literal["OUTGOING", "INCOMING"] = Field(alias="Direction")
    sent_at: str = Field(alias="Sent At")

    model_config = {"populate_by_name": True}


class Message(BaseModel):
    """A LinkedIn inbox message."""

    conversation_id: str = Field(alias="CONVERSATION ID")
    from_member: str = Field(alias="FROM")
    to_member: str | None = Field(default=None, alias="TO")
    content: str = Field(alias="CONTENT")
    date: str = Field(alias="DATE")
    subject: str | None = Field(default=None, alias="SUBJECT")
    folder: str | None = Field(default=None, alias="FOLDER")

    model_config = {"populate_by_name": True}


class ChangeLogEntry(BaseModel):
    """A LinkedIn API changelog entry."""

    id: str
    method: str | None = None
    resource_name: str | None = Field(default=None, alias="resourceName")
    captured_at: int | None = Field(default=None, alias="capturedAt")
    processed_at: int | None = Field(default=None, alias="processedAt")

    model_config = {"populate_by_name": True}

    @property
    def captured_datetime(self) -> datetime | None:
        """Convert capturedAt timestamp to datetime."""
        if self.captured_at:
            return datetime.fromtimestamp(self.captured_at / 1000)
        return None

    @property
    def processed_datetime(self) -> datetime | None:
        """Convert processedAt timestamp to datetime."""
        if self.processed_at:
            return datetime.fromtimestamp(self.processed_at / 1000)
        return None


T = TypeVar("T")


class PaginatedResponse(BaseModel, Generic[T]):
    """Generic paginated response."""

    items: list[T]
    total: int
    page: int = 1

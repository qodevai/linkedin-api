"""Tests for Pydantic models."""

import pytest

from linkedin.models import ChangeLogEntry, Connection, Invitation, Message


class TestConnection:
    def test_parse_connection(self):
        data = {
            "URL": "https://linkedin.com/in/johndoe",
            "First Name": "John",
            "Last Name": "Doe",
            "Email Address": "john@example.com",
            "Company": "Acme Inc",
            "Position": "Engineer",
            "Connected On": "01 Jan 2025",
        }
        conn = Connection.model_validate(data)

        assert conn.url == "https://linkedin.com/in/johndoe"
        assert conn.first_name == "John"
        assert conn.last_name == "Doe"
        assert conn.email == "john@example.com"
        assert conn.company == "Acme Inc"
        assert conn.position == "Engineer"
        assert conn.connected_on == "01 Jan 2025"

    def test_optional_fields(self):
        data = {
            "URL": "https://linkedin.com/in/johndoe",
            "First Name": "John",
            "Last Name": "Doe",
            "Connected On": "01 Jan 2025",
        }
        conn = Connection.model_validate(data)

        assert conn.email is None
        assert conn.company is None
        assert conn.position is None


class TestInvitation:
    def test_parse_outgoing_invitation(self):
        data = {
            "To": "Jane Smith",
            "inviteeProfileUrl": "https://linkedin.com/in/janesmith",
            "Message": "Hi Jane, let's connect!",
            "Direction": "OUTGOING",
            "Sent At": "01/15/25, 10:30 AM",
        }
        inv = Invitation.model_validate(data)

        assert inv.to == "Jane Smith"
        assert inv.invitee_profile_url == "https://linkedin.com/in/janesmith"
        assert inv.message == "Hi Jane, let's connect!"
        assert inv.direction == "OUTGOING"
        assert inv.sent_at == "01/15/25, 10:30 AM"

    def test_parse_incoming_invitation(self):
        data = {
            "To": "Me",
            "inviteeProfileUrl": "https://linkedin.com/in/me",
            "Direction": "INCOMING",
            "Sent At": "01/15/25, 10:30 AM",
        }
        inv = Invitation.model_validate(data)

        assert inv.direction == "INCOMING"
        assert inv.message is None


class TestMessage:
    def test_parse_message(self):
        data = {
            "CONVERSATION ID": "conv-123",
            "FROM": "John Doe",
            "TO": "Jane Smith",
            "CONTENT": "Hello!",
            "DATE": "2025-01-15 10:30:00 UTC",
            "SUBJECT": "Re: Meeting",
            "FOLDER": "INBOX",
        }
        msg = Message.model_validate(data)

        assert msg.conversation_id == "conv-123"
        assert msg.from_member == "John Doe"
        assert msg.to_member == "Jane Smith"
        assert msg.content == "Hello!"
        assert msg.date == "2025-01-15 10:30:00 UTC"
        assert msg.subject == "Re: Meeting"
        assert msg.folder == "INBOX"


class TestChangeLogEntry:
    def test_parse_changelog_entry(self):
        data = {
            "id": "entry-123",
            "method": "GET",
            "resourceName": "/connections",
            "capturedAt": 1705312200000,  # 2024-01-15 10:30:00 UTC
            "processedAt": 1705312260000,  # 2024-01-15 10:31:00 UTC
        }
        entry = ChangeLogEntry.model_validate(data)

        assert entry.id == "entry-123"
        assert entry.method == "GET"
        assert entry.resource_name == "/connections"
        assert entry.captured_at == 1705312200000
        assert entry.processed_at == 1705312260000

    def test_datetime_properties(self):
        data = {
            "id": "entry-123",
            "capturedAt": 1705312200000,
            "processedAt": 1705312260000,
        }
        entry = ChangeLogEntry.model_validate(data)

        assert entry.captured_datetime is not None
        assert entry.processed_datetime is not None

    def test_datetime_properties_none(self):
        data = {"id": "entry-123"}
        entry = ChangeLogEntry.model_validate(data)

        assert entry.captured_datetime is None
        assert entry.processed_datetime is None

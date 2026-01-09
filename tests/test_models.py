"""Tests for Pydantic models and utilities."""

from linkedin.models import ChangeLogEntry, Connection, Invitation, Message
from linkedin.utils import normalize_linkedin_url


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
            "From": "John Doe",
            "inviteeProfileUrl": "https://linkedin.com/in/janesmith",
            "inviterProfileUrl": "https://linkedin.com/in/johndoe",
            "Message": "Hi Jane, let's connect!",
            "Direction": "OUTGOING",
            "Sent At": "01/15/25, 10:30 AM",
        }
        inv = Invitation.model_validate(data)

        assert inv.to == "Jane Smith"
        assert inv.from_field == "John Doe"
        assert inv.invitee_profile_url == "https://linkedin.com/in/janesmith"
        assert inv.inviter_profile_url == "https://linkedin.com/in/johndoe"
        assert inv.message == "Hi Jane, let's connect!"
        assert inv.direction == "OUTGOING"
        assert inv.sent_at == "01/15/25, 10:30 AM"

    def test_parse_incoming_invitation(self):
        data = {
            "To": "Me",
            "From": "Someone",
            "inviteeProfileUrl": "https://linkedin.com/in/me",
            "Direction": "INCOMING",
            "Sent At": "01/15/25, 10:30 AM",
        }
        inv = Invitation.model_validate(data)

        assert inv.direction == "INCOMING"
        assert inv.message is None
        assert inv.inviter_profile_url is None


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
            "id": 2689124505,
            "method": "ACTION",
            "resourceName": "invitations",
            "resourceUri": "invitationsV2",
            "resourceId": "7410588365093363712",
            "capturedAt": 1705312200000,
            "processedAt": 1705312260000,
            "owner": "urn:li:person:WqK8jWX-9q",
            "actor": "urn:li:person:WqK8jWX-9q",
            "activityStatus": "SUCCESS",
            "activityId": "2e0ffdb4-0a9e-4aed-8c75-14cc6f7c417f",
            "configVersion": 8,
            "methodName": "verifyAndCreate",
        }
        entry = ChangeLogEntry.model_validate(data)

        assert entry.id == 2689124505
        assert entry.method == "ACTION"
        assert entry.resource_name == "invitations"
        assert entry.resource_uri == "invitationsV2"
        assert entry.resource_id == "7410588365093363712"
        assert entry.captured_at == 1705312200000
        assert entry.processed_at == 1705312260000
        assert entry.owner == "urn:li:person:WqK8jWX-9q"
        assert entry.actor == "urn:li:person:WqK8jWX-9q"
        assert entry.activity_status == "SUCCESS"
        assert entry.activity_id == "2e0ffdb4-0a9e-4aed-8c75-14cc6f7c417f"
        assert entry.config_version == 8
        assert entry.method_name == "verifyAndCreate"

    def test_datetime_properties(self):
        data = {
            "id": 123,
            "capturedAt": 1705312200000,
            "processedAt": 1705312260000,
        }
        entry = ChangeLogEntry.model_validate(data)

        assert entry.captured_datetime is not None
        assert entry.processed_datetime is not None

    def test_datetime_properties_none(self):
        data = {"id": 123}
        entry = ChangeLogEntry.model_validate(data)

        assert entry.captured_datetime is None
        assert entry.processed_datetime is None

    def test_minimal_entry(self):
        """Test that only id is required."""
        data = {"id": 456}
        entry = ChangeLogEntry.model_validate(data)

        assert entry.id == 456
        assert entry.method is None
        assert entry.resource_name is None
        assert entry.owner is None
        assert entry.activity is None


class TestNormalizeLinkedInUrl:
    def test_normalize_url(self):
        url = "https://www.LinkedIn.com/in/johndoe/"
        assert normalize_linkedin_url(url) == "https://www.linkedin.com/in/johndoe"

    def test_normalize_removes_trailing_slash(self):
        url = "https://linkedin.com/in/johndoe///"
        assert normalize_linkedin_url(url) == "https://linkedin.com/in/johndoe"

    def test_normalize_strips_whitespace(self):
        url = "  https://linkedin.com/in/johndoe  "
        assert normalize_linkedin_url(url) == "https://linkedin.com/in/johndoe"

    def test_returns_none_for_non_linkedin_url(self):
        url = "https://example.com/profile"
        assert normalize_linkedin_url(url) is None

    def test_returns_none_for_none_input(self):
        assert normalize_linkedin_url(None) is None

    def test_returns_none_for_empty_string(self):
        assert normalize_linkedin_url("") is None

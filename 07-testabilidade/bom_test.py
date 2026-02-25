import pytest
from bom import UserRegistrationService


class MockEmailSender:
    def __init__(self):
        self.sent_emails: list[dict] = []

    def send(self, to: str, subject: str, body: str) -> None:
        self.sent_emails.append({"to": to, "subject": subject, "body": body})


@pytest.fixture
def mock_sender():
    return MockEmailSender()


@pytest.fixture
def service(mock_sender):
    return UserRegistrationService(email_sender=mock_sender)


def test_register_returns_user_dict(service):
    user = service.register("Ana", "ana@exemplo.com")
    assert user == {"name": "Ana", "email": "ana@exemplo.com"}


def test_register_sends_welcome_email(service, mock_sender):
    service.register("Ana", "ana@exemplo.com")
    assert len(mock_sender.sent_emails) == 1
    email = mock_sender.sent_emails[0]
    assert email["to"] == "ana@exemplo.com"
    assert "Bem-vindo" in email["subject"]


def test_welcome_email_contains_user_name(service, mock_sender):
    service.register("Carlos", "carlos@exemplo.com")
    email = mock_sender.sent_emails[0]
    assert "Carlos" in email["body"]


def test_no_email_sent_before_register(mock_sender):
    assert len(mock_sender.sent_emails) == 0

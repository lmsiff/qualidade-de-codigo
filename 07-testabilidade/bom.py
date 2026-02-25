import smtplib
from typing import Protocol


class EmailSender(Protocol):
    def send(self, to: str, subject: str, body: str) -> None:
        ...


class SmtpEmailSender:
    def __init__(self, host: str, port: int, user: str, password: str):
        self.host = host
        self.port = port
        self.user = user
        self.password = password

    def send(self, to: str, subject: str, body: str) -> None:
        message = f"Subject: {subject}\n\n{body}"
        with smtplib.SMTP(self.host, self.port) as server:
            server.login(self.user, self.password)
            server.sendmail(self.user, to, message)
        print(f"E-mail enviado para {to}")


class UserRegistrationService:
    def __init__(self, email_sender: EmailSender):
        self._email_sender = email_sender

    def register(self, name: str, email: str) -> dict:
        user = {"name": name, "email": email}
        self._email_sender.send(
            to=email,
            subject="Bem-vindo!",
            body=f"Olá, {name}! Sua conta foi criada com sucesso.",
        )
        return user


if __name__ == "__main__":
    real_sender = SmtpEmailSender("smtp.empresa.com", 587, "sistema@empresa.com", "senha")
    service = UserRegistrationService(email_sender=real_sender)
    service.register("Ana", "ana@exemplo.com")

from abc import ABC, abstractmethod


class NotificationChannel(ABC):
    @abstractmethod
    def send(self, user: dict, message: str) -> None:
        pass

    def send_premium(self, user: dict, message: str) -> None:
        self.send(user, f"[PREMIUM] {message}")


class EmailChannel(NotificationChannel):
    def send(self, user: dict, message: str) -> None:
        print(f"[EMAIL] Para: {user['email']} | Msg: {message}")

    def send_premium(self, user: dict, message: str) -> None:
        print(f"[EMAIL-PREMIUM] Template especial para {user['email']}: {message}")


class SMSChannel(NotificationChannel):
    def send(self, user: dict, message: str) -> None:
        print(f"[SMS] Para: {user['phone']} | Msg: {message}")


class PushChannel(NotificationChannel):
    def send(self, user: dict, message: str) -> None:
        print(f"[PUSH] Para: {user['device_id']} | Msg: {message}")


class NotificationService:
    def __init__(self):
        self._channels: dict[str, NotificationChannel] = {}

    def register(self, name: str, channel: NotificationChannel) -> None:
        self._channels[name] = channel

    def notify(self, user: dict, message: str, channel_name: str) -> None:
        channel = self._channels.get(channel_name)
        if channel is None:
            print(f"Canal desconhecido: {channel_name}")
            return

        if user.get("premium"):
            channel.send_premium(user, message)
        else:
            channel.send(user, message)


if __name__ == "__main__":
    service = NotificationService()
    service.register("email", EmailChannel())
    service.register("sms", SMSChannel())
    service.register("push", PushChannel())

    user = {"email": "a@b.com", "phone": "11999", "device_id": "abc123", "premium": True}
    service.notify(user, "Olá!", "email")
    service.notify(user, "Olá!", "sms")

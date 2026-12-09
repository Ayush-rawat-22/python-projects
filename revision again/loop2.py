from abc import ABC, abstractmethod


class Notification(ABC):

    @abstractmethod
    def send(self, message):
        pass


class Email(Notification):

    def send(self, message):
        return f"Email sent: {message}"


class SMS(Notification):

    def send(self, message):
        # Simulate failure
        raise Exception("SMS service unavailable!")


class Push(Notification):

    def send(self, message):
        # Simulate failure
        raise Exception("Push service failed!")


def safe_send(notification, message):
    try:
        return notification.send(message)

    except Exception as e:
        print(f"{notification.__class__.__name__} failed → {e}")

        if isinstance(notification, SMS):
            return Email().send(message)

        elif isinstance(notification, Push):
            return SMS().send(message)

        else:
            return f"All channels failed for: {message}"


notifications = [Email(), SMS(), Push()]

for n in notifications:
    print(f"{n.__class__.__name__} → {safe_send(n, 'Hello Ayush!')}")
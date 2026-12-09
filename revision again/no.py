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
        return f"SMS sent: {message}" 

class Push(Notification):
    def send(self, message):
        return f"Push sent: {message}" 

notifications = [
    Email(),
    SMS(),
    Push()
]

for n in notifications:
    print(f"{n.__class__.__name__} → {n.send('Hello Ayush!')}")



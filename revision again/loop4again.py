from abc import ABC, abstractmethod
class Contact:

    def __init__(self,name,number,address):

        if len(str(number)) != 10:
            raise ValueError(
                "Number must contain 10 digits"
            )

        self.name = name
        self.number = number
        self.address=address
class notification(ABC):
    @abstractmethod
    def send(self,message):
        pass
class sms(notification):
    def __init__(self,contact):
        self.contact=contact
    def send(self,message):
        if not message:
            raise ValueError (" type message to send ")
        return f"send the message to {self.contact.name} send -- {message}"
class email(notification):
    def __init__(self,contact):
        self.contact=contact
    def send(self,message):
        if not message :
            raise ValueError ("type message to send")
        return f"send message to {self.contact.name} -- {message}"
def safe_sending(notifi_obj,message):
    try:
        return notifi_obj.send(message)
    except Exception as e:
        return f"sending fail :{e}"
ayush=Contact("ayush",9926534495,"ayush@gmail")
punck=Contact("cm",8484997642,"pun@gamil")
bat=Contact("batman",8540987632,"gotham@gamil")
s1=sms(ayush)   
s2=sms(punck) 
s3=sms(bat)
e1=email(ayush)
print(e1.send(" i am ayush rawat an intern data analyst in accenture hyderabad"))
print(s3.send("gotham is safe because of the batman"))
print(s2.send("ready for survivour series "))
print(safe_sending(s2,"movie no wwe"))
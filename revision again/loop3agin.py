from abc import ABC, abstractmethod
class notification(ABC):
    @abstractmethod
    def send(self,message):
        pass
class sms(notification):
    def __init__(self,name,number):
      self.name=name 
      if len(str(number)) != 10 :
       raise ValueError ("not a valid number")
      self.number=number
    def send(self,message):
       if not message :
          raise ValueError ("type the message for sending")
       return f"message is sended to number  {self.name} message is {message} to {self.number}"


class email(notification):
   def __init__(self,name,address):
      self.name=name
      self.address=address
   def send(self,message):
      return f"send the message {self.address} and {message}"
      

           
def safe_sending(nitification_obj,message):
   try :
      return  nitification_obj.send(message)
   except Exception as e:
      return f"sending fail :{e}"
s1=sms("ayush" , 9926534495)
print(s1.send("we are sending hello to cool"))
s2 =sms("harsh" , 1010101010)
safe_sending(s2,"hello")
e1=email("ayush" , "ayush@gmail")
print(e1.send("hello i am ayush an intern data analyst in accenture hyderabad"))


try :
 a = int(input("entre the first number :"))
 b=int(input("entre the number :"))
 print("entre the operation symbol you want to execute ")
 o=input("entre the number : ")
 match o :
  case "+":
   print ( a +b)
  case "-":
   print (a-b)
  case "*":
   print (a*b)
  case "%":
   print (a%b)
  case default :
    print ("there was an error ")
  
except Exception as e:
 print("entre the valilde value of number")

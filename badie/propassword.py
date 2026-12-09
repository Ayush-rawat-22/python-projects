password="lolkholjhol"
total_attempt=3
attempt=0
while attempt<total_attempt :
    entrepassword=input("entre the password")
    if (entrepassword == password):
        print("successfully login")
    else :
        attempt +=1
        remaining= total_attempt-attempt
        if remaining >0 :
            print("try again left attempt {remaining}")
        else:
            print("no attempt is left ")
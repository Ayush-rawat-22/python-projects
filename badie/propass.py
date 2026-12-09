password="ar6969"
total_attempt=4
attempt=0
while attempt <total_attempt :
    entrepass=input("entre the password")
    if (entrepass== password):
        print("loged in successful")
    else :
        attempt +=1
        remaining= total_attempt - attempt
        if remaining >0:
            print("try again . you have {remaining} attempts")
        elif (remaining==2) :
            print("hint it start with ar")
        else :
            print("no attempt left")
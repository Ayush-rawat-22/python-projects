#str="ary210"
#print(str.isalnum())
str2="coding in python is fun"
sum=0
vowels=['a','e','i','o','u']
for char in str2 :
    if(char in vowels):
        sum +=1
print(f" the toatl sum is {sum}")
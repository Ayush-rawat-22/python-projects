#011235813
def fib(n):
    if(n==0 or n==1):
        return n
    return fib(n-2)+ fib(n-1)
print(fib(5))
print(fib(8))
print(fib(6))
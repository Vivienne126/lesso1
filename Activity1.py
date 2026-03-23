#Function 1
def fun1(n):
    return n*(n+1)/2
print(fun1(4))

#Function 2
def fun2(n):
    sum=0
    for i in range (0 , n):
        sum=sum+i
    return sum
print(fun2(4))

#Function 3
def fun3(n):
    sum=0
    for i in range(0,n):
        for j in range (0,i):
            sum=sum+1
    return sum
print(fun3(4))
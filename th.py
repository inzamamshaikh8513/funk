def recurfactor(n):
    if n==1:
        return n
    else:
        return n*recurfactor(n-1)
    
num = int(input("enter a number: "))    



if num < 0:
    print("Numbers lower than 0 have no factorials")
elif num == 0:
    print("The factorial is 1")   
else:
    print("The factorial of", num, "is", recurfactor(num))
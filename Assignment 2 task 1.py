# Task 1


a=int(input("Enter 1st number"))
b=int(input("Enter 2nd number"))
c=input("select an operation(add, subtract, multiply, divide, modulo, exponentiation, floor division): ")


if c=="add":
    print(a+b)
elif c=="subtract":
    print(a-b)
elif c=="multiply":
    print(a*b)
elif c=="divide":
    print(a/b)
elif c=="modulo":
    print(a%b)
elif c=="exponentiation":
    print(a**b)
elif c=="floor division":
    print(a // b)
else:
    print("Invalid operation")

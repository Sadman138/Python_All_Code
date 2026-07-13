num1=input("Enter a number1:")
num2=input("Enter a number2:")
num3=input("Enter a number3:")

if num1>num2:
    if num1>num3:
        print(num1)
if num2>num1:
    if num2>num3:
        print(num2)
else:
    print(num3)
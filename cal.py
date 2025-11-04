print("simple calucaltor")

print("choose opertor: +, -, *, /, %")

num1 = float(input("Enter a first number"))
num2 = float(input("Enter a second number"))

cal = input("Enter a oprertor")

if cal == "+":
    print("Result",num1+num2)
elif cal == "-":
    print("Result",num1-num2)
elif cal == "*":
    print("Result",num1*num2)
elif cal == "/":
    print("Result",num1/num2)
elif cal == "%":
    print("Result",num1%num2)
else:
    print("invaild")
# num1=int(input("Enter first number: "))
# num2=int(input("Enter second number: "))
# print(f"{num1} + {num2} = {num1 + num2}")


# num1=int(input("Enter first number: "))
# num2=int(input("Enter second number: "))
# print(f"{num1} + {num2} = {num1 + num2}")
# print(f"{num1} - {num2} = {num1 - num2}")
# print(f"{num1} * {num2} = {num1 * num2}")
# if num2 != 0:
#     print(f"{num1} / {num2} = {num1 / num2}")
# else:
#     print("zero error ")







num1=int(input("Enter first number: "))
op=input("Enter operator: ")
num2=int(input("Enter second number: "))

if op=="+":
    print(f"{num1} {op} {num2} = {num1 + num2}")
elif op=="-":
    print(f"{num1} {op} {num2} = {num1 - num2}")
elif op=="*":
    print(f"{num1} {op} {num2} = {num1 * num2}")
elif op=="%":
    if num2!=0:
        print(f"{num1} {op} {num2} = {num1 % num2}")
    else:
        print("zero is error ")
elif op=="**":
    if num1==0 and num2 < 0:
        print("zero is error ")
    else:
        print(f"{num1} {op} {num2} = {num1 ** num2}")
elif op=="//":
    if num2 != 0:
        print(f"{num1} {op} {num2} = {num1 // num2}")
    else:
        print("zero is error ")
elif op=="/":
    if num2 != 0:
        print(f"{num1} {op} {num2} = {num1 / num2}")
    else:
        print("zero error ")
else:
    print("Invalid Operator")
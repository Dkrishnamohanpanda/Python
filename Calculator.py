a =int(input("Enter your 1st number"))
b = int(input("Enter your second number"))

Op = input("Enter the action(+,-,*,/,**,%) you want to perform")
if(Op == '+'):
    print(a+b)
elif(Op == '-'):
    print(a-b)
elif(Op == '*'):
    print(a*b)
elif(Op == '/'):
    print(a/b)
elif Op == '**':
    print(a ** b)
else:
    print("Invalid Input")


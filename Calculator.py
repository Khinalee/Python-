a = int(input("Enter Num1:"))
c = int(input("Enter Num2:"))
b = input("Enter Action (+,-,*,/):")
d = 0
if b == "+":
    d = a + c
elif b == "-":
    d = a - c
elif b == "*":
    d = a * c
elif b == "/":
    d = a / c
else:
    print("Nadarim!!!!!!!!!!!!!!")
print(d)
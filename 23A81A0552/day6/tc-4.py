#ask for an age print below , vaild or above for the 18 -60 rule.
age = int(input("Enter your age: "))
if age < 18:
    print("Below valid age")
elif age > 60:
    print("Above valid age")
else:
    print("Valid age")
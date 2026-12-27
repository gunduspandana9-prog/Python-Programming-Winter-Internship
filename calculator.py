a=int(input("enter the number a:"))
b=int(input("enter the number b:"))
c=input("enter the operator(+,-,*,/,//):")
if c == '+':
  print(a+b)
elif c=='-':
  print(a-b)
elif c=="*":
  print(a*b)
elif c=='/':
  if b!=0:
    print("can't divided by zero")
  else:
    print(a/b)
elif c=="//":
  if b!=0:
    print("can't divided by zero")
  else:
    print(a//b)
else:
  print("ERROR!")

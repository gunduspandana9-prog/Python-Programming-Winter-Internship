maths=int(input("Enter the Maths Marks:"))
science=int(input("Enter the Science Marks:"))
ds=int(input("enter the ds Marks:"))
py=int(input("enter the python Marks:"))
SQL=int(input("enter the SQL Marks:"))
total=maths+science+ds+py+SQL
percentage=total/500*100
print(total,"Total")
print(percentage,"percentage")
if percentage>90:
  print("A grade")
elif percentage>75:
  print("B grade")
elif percentage>50:
  print("C grade")
elif percentage>35:
  print("D grade")
else:
  print("FAIL")

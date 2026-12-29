#Write a program that prints the multiplication table of any number the user enters, using a for loop.
num=int(input("enter the number:"))
for i in range(1,11):
    print(num,"*",i,"=",num*i)

#revers string
#py script to reverse a user define string
name=input("enter your's name:")
surname=input("enter your's surname:")
fullname=name + " " + surname
reverse=fullname[::-1]
print(fullname,"reverse =", reverse)
#List Comprehensions

''' Let’s say I give you a list saved in a variable:
 a = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]. 
 Write one line of Python that takes this list a and makes 
 a new list that has only the even elements of this list in it.'''

a = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
print(a)
print( )
b = [number for number in a if number % 2 == 0]
print(b)

'''numbers=int(input("enter any numbers  from list :"))
if numbers%2 ==0:
	print("it is a even numbers :",numbers)
else:
	print("it is a odd numbers :",numbers)'''

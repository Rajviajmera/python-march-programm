#Create lists
numbers = [7,3,13,6,8,17,22,5,1,2,4,15,9,10,12,14,11]
less_5_nums = []
less_all_nums =[]
#Instead of printing the elements one by one, make a new list that has all the elements less than 5 from this list in it and print out this new list.
for num in numbers:
    if num < 10: #Compare numbers in list against 5
        less_5_nums.append(num) #Add numbers that are less than 5 to our list
        less_5_nums.sort() # Sort list
#Print the List
print(less_5_nums)
print()

# Ask the user for a number and return a list that contains only elements from the original list a that are smaller than that number given by the user.
num = int(input("Enter a number: ")) #Get a number from user
for n in numbers:
    if n < num: #Compare user number against numbers in list
        less_all_nums.append(n) #Add numbers that are less than user name to our list
        less_all_nums.sort() # Sort list
#Print the list
print(less_all_nums)
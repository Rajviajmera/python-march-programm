print("welcome to Rock Paper Scissors game")
print("i hope you enjoy this game")
print()
choice_1=int(input("for player 1st\nenter 1 for Rock\nenter 2 for Paper\nenter 3 for Scissors\nenter your vaild choice :"))
print()
choice_2=int(input("for player 2nd\nenter 1 for Rock\nenter 2 for Paper\nenter 3 for Scissors\nenter your vaild choice :"))
print()
if choice_1==1 or choice_2==3 :
	print("Rock win")
elif choice_1==2 or choice_2==1:
	print("Paper win")
elif choice_1==3 or choice_2==2:
	print("Scissors win")
elif choice_1==choice_2:
	print("it is a tie")

else:
	print("enter vaild choice")
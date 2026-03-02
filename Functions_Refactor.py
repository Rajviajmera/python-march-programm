#Functions Refactor
def print_verticals(grid_size):
	vertical_string = "|"
	for i in range(grid_size):
		vertical_string += "    |"
	print(vertical_string)

def print_horizontals(grid_size):
	horiz_string = " "
	for i in range(grid_size):
		horiz_string += "  ---"
	print(horiz_string)
	
grid_size = int(input("enter any digit :"))
print_horizontals(grid_size)
for i in range(grid_size):
	print_verticals(grid_size)
	print_horizontals(grid_size)
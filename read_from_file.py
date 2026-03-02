counts = {}

with open("names.txt", "r") as file:
    for line in file:
        name = line.strip()   # remove newline and spaces
        
        if name in counts:
            counts[name] += 1
        else:
            counts[name] = 1

# Print results
for name, count in counts.items():
    print(name, ":", count)
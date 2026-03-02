import matplotlib.pyplot as plt
import pandas as pd

# 1. Sample Data
no = int(input("Enter number of children: "))

# Create empty list
data_list = []   
for i in range(no):
    name = input("Enter child name: ")
    birthday_month = input("Enter birthday month: ")

    data_list.append({
        "Name": name,
        "Birthday": birthday_month
    })

# Create DataFrame
df = pd.DataFrame(data_list)

# 2. Count occurrences of each month
birthday_counts = df['Birthday'].value_counts()

# 3. Create Bar Chart
plt.bar(birthday_counts.index, birthday_counts.values, color="green")

# 4. Customize
plt.title('Birthdays by Month')
plt.xlabel('Month')
plt.ylabel('Number of Birthdays')
plt.grid(axis='y', linestyle='--', alpha=0.3)

# 5. Display
plt.show()
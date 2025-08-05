my_list = ["10", "20", "30", "40"]
my_list.insert(1, "15")  # Insert "15" at index 1

for item in ["50", "60", "70"]:
    my_list.append(item)  # Append each item to the list

# Safely remove '7' only if it exists
if '7' in my_list:
    my_list.remove('7')

# Convert to integers for proper sorting
my_list = [int(item) for item in my_list]

# Sort the list
my_list.sort()

# Find index of 30 (as an integer)
index = my_list.index(30)

print(index)
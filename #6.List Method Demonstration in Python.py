# List Method Demonstration in Python

# Initial list
my_list = [10, 20, 30]
print("Original List:", my_list)

# 1. Append - Adds a single element at the end
my_list.append(40)
print("After append(40):", my_list)

# 2. Extend - Adds multiple elements at the end
my_list.extend([50, 60])
print("After extend([50, 60]):", my_list)

# 3. Insert - Adds element at a specific index (Add operation)
my_list.insert(2, 25)  # Insert 25 at index 2
print("After insert(2, 25):", my_list)

# 4. Remove - Deletes the first occurrence of a value
my_list.remove(20)  # Removes first occurrence of 20
print("After remove(20):", my_list)

# 5. Pop - Removes and returns element at the given index (default is last)
popped_item = my_list.pop()
print("After pop():", my_list)
print("Popped Item:", popped_item)

# 6. Delete using 'del'
del my_list[1]  # Deletes the element at index 1
print("After del my_list[1]:", my_list)



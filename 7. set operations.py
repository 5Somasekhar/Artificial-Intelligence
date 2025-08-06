# Define two sets
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print("Set A:", set_a)
print("Set B:", set_b)

# 1. Union
union_set = set_a | set_b
print("Union (A | B):", union_set)

# 2. Intersection
intersection_set = set_a & set_b
print("Intersection (A & B):", intersection_set)

# 3. Difference
difference_a_b = set_a - set_b
difference_b_a = set_b - set_a
print("Difference (A - B):", difference_a_b)
print("Difference (B - A):", difference_b_a)

# 4. Symmetric Difference
symmetric_diff = set_a ^ set_b
print("Symmetric Difference (A ^ B):", symmetric_diff)

# 5. Subset and Superset
print("Is A subset of B?", set_a.issubset(set_b))
print("Is A superset of B?", set_a.issuperset(set_b))

# 6. Disjoint
print("Are A and B disjoint?", set_a.isdisjoint(set_b))

# 7. Adding an element to a set
set_a.add(10)
print("Set A after adding 10:", set_a)

# 8. Removing an element
set_a.remove(1)
print("Set A after removing 1:", set_a)

# Add and remove employee names from a list.
employee_list = ["Omkar", "Amit", "Pramit", "Aryan", "Arjun", "Yug"]

print("Before adding Rohit:", employee_list)
employee_list.append("Rohit")
# append() inserts the new name at the end of the list.
print("After adding Rohit:", employee_list)

employee_list.remove("Amit")
# remove() deletes the first matching name from the list.
print("After removing Amit:", employee_list)

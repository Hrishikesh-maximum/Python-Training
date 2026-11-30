# Iterating through dictionary keys and values.
student_dict = {
    "Roll No": 12,
    "Name": "Neha",
    "STD": 9,
    "Marks": 90,
}

print("Keys:")
for student_key in student_dict.keys():
    # Print one key from the dictionary during each loop cycle.
    print(student_key)

print("Values:")
for student_value in student_dict.values():
    # Print one value from the dictionary during each loop cycle.
    print(student_value)

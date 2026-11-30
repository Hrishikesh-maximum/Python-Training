# Viewing all keys and all values in a dictionary.
student_dict = {
    "Roll No": 12,
    "Name": "Neha",
    "STD": 9,
    "Marks": 90,
}

keys = student_dict.keys()
# keys() provides a view of all key names in the dictionary.
print("Keys:", keys)

values = student_dict.values()
# values() provides a view of all stored values.
print("Values:", values)

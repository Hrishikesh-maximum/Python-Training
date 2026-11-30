# Accessing dictionary values by key or with get().
student_dict = {
    "Roll No": 12,
    "Name": "Neha",
    "STD": 9,
    "Marks": 90,
}

# Access a value using its key.
roll = student_dict["Roll No"]
# Direct indexing works when the key is guaranteed to exist.
print("Roll No:", roll)

# Access a value safely using get().
roll_get = student_dict.get("Roll No")
print("Roll No using get():", roll_get)

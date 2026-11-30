# Creating, updating, and adding values to a dictionary.
student_dict = {
    "Roll No": 12,
    "Name": "Neha",
    "STD": 9,
    "Marks": 90,
}

# Update an existing value.
student_dict["Marks"] = 100
# Printing confirms that the existing Marks value was updated.
print("Updated dictionary:", student_dict)

# Add a new key-value pair.
student_dict["School"] = "Saraswati"
# Printing confirms that a new key-value pair was added.
print("Dictionary after adding School:", student_dict)

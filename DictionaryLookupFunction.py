# Using a function to safely look up a dictionary value.
student_dict = {
    "Roll No": 12,
    "Name": "Neha",
    "STD": 9,
    "Marks": 90,
}


def get_student_marks(name):
    """Return a student's value or a message when the key is missing."""
    # get() returns the fallback text if name is not a dictionary key.
    return student_dict.get(name, "Student not found")


# Search for the "Marks" key and display its value.
print(get_student_marks("Marks"))

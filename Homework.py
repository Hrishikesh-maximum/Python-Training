# Question 1: Create and display Rahul's student details and age.
student = {
    "Name": "Rahul",
    "Age": 20,
    "Branch": "Computer Engineering",
}

print("Student details:", student)
print("Student age:", student["Age"])

# Question 2: Display the Mouse price and update the Keyboard price.
products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1000,
}

print("Mouse price:", products["Mouse"])
products["Keyboard"] = 1200
print("Updated products:", products)


# Question 3: Return a grade based on the student's marks.
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    if marks >= 75:
        return "B"
    if marks >= 50:
        return "C"
    return "F"


# Question 4: Return the integer with its digits reversed.
def reverse_number(number):
    sign = -1 if number < 0 else 1
    number = abs(number)
    reversed_number = 0

    while number > 0:
        reversed_number = reversed_number * 10 + number % 10
        number //= 10

    return sign * reversed_number


print("Grade for 85 marks:", calculate_grade(85))
print("Reverse of 12345:", reverse_number(12345))

# Calculate a circle's area using pi approximated as 3.14.
def circle_area(radius):
    """Calculate the area using the formula pi times radius squared."""
    return 3.14 * radius * radius


radius = int(input("Enter radius: "))
# Pass the entered radius to the calculation function.
print("Area of circle:", circle_area(radius))

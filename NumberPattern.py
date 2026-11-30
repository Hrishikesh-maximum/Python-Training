# Print an increasing right-aligned number pattern.
for row in range(1, 6):
    # The inner loop prints one row with row-numbered items.
    for number in range(row):
        print(number, end=" ")
    print()

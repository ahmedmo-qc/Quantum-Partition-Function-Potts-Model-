count = 0

# Iterate over possible values of a, b, and c
for a in range(1, 10):  # a is a non-zero digit
    for b in range(10):  # b can be any digit
        for c in range(10):  # c can be any digit
            # Calculate the value of the left-hand side of the equation
            lhs = (100*a + 10*b + c) / (100*c + 10*b + a)
            # Calculate the value of the right-hand side of the equation
            rhs = 2 - c/a
            # Check if lhs and rhs are equal
            if abs(lhs - rhs) < 1e-9:  # Use a small tolerance to account for floating-point precision
                count += 1

print("Number of triples (a, b, c) that satisfy the given conditions:", count)

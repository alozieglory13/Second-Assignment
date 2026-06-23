def print_pattern_table(n):

    # Multiplication tables
    for i in range(1, n + 1):
        print("\nTable of", i)

        for j in range(1, n + 1):
            result = i * j

            # Highlight multiples of 3, 5, or 7
            if result % 3 == 0 or result % 5 == 0 or result % 7 == 0:
                print(f"{i} x {j} = {result} *")
            else:
                print(f"{i} x {j} = {result}")

    # Triangle Pattern
    print("\nTriangle Pattern")
    for i in range(1, n + 1):
        for j in range(i):
            print("*", end=" ")
        print()


# Main code
print_pattern_table(10)

print_pattern_table(15)
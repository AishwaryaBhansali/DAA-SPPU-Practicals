# Binomial Coefficient using Dynamic Programming

def binomial_coefficient(n, r):
    # Create a DP table
    C = [[0 for x in range(r + 1)] for y in range(n + 1)]

    # Bottom-up calculation
    for i in range(n + 1):
        for j in range(min(i, r) + 1):
            # Base Cases
            if j == 0 or j == i:
                C[i][j] = 1
            else:
                C[i][j] = C[i - 1][j - 1] + C[i - 1][j]

    return C[n][r]


# Main Program
print("Binomial Coefficient using Dynamic Programming\n")
n = int(input("Enter n (total items): "))
r = int(input("Enter r (items to choose): "))

print(f"\nThe value of C({n}, {r}) is: {binomial_coefficient(n, r)}")

# Display the full Pascal’s Triangle for visualization
print("\nPascal's Triangle up to n:")
for i in range(n + 1):
    for j in range(i + 1):
        print(binomial_coefficient(i, j), end=" ")
    print()

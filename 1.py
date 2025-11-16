# Recursive Fibonacci function with step count
step_count_recursive = 0

def fibonacci_recursive(n):
    global step_count_recursive
    step_count_recursive += 1  # Counting each recursive call

    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


# Iterative Fibonacci function with step count
def fibonacci_iterative(n):
    step_count_iterative = 0
    a, b = 0, 1

    if n == 0:
        return 0, step_count_iterative
    elif n == 1:
        return 1, step_count_iterative

    for i in range(2, n + 1):
        c = a + b
        a = b
        b = c
        step_count_iterative += 1  # Counting each iteration

    return b, step_count_iterative


# Main Program
n = int(input("Enter term number: "))

# Recursive Fibonacci
fib_rec = fibonacci_recursive(n)
print(f"\nRecursive Fibonacci of {n} = {fib_rec}")
print(f"Recursive Step Count = {step_count_recursive}")

# Iterative Fibonacci
fib_iter, step_count_iter = fibonacci_iterative(n)
print(f"\nIterative Fibonacci of {n} = {fib_iter}")
print(f"Iterative Step Count = {step_count_iter}")

# Program to display the Fibonacci sequence up to n-th term

# This function generates the Fibonacci series
def fibonacci(n):
    n1, n2 = 0, 1
    count = 0
    
    # Check if the number of terms is valid
    if n <= 0:
        print("Please enter a positive integer")
    # If there is only one term, return n1
    elif n == 1:
        print("Fibonacci sequence up to", n, ":")
        print(n1)
    # Generate fibonacci sequence
    else:
        print("Fibonacci sequence:")
        while count < n:
            print(n1)
            nth = n1 + n2
            # Update values
            n1 = n2
            n2 = nth
            count += 1

# Get input from the user
num_terms = int(input("How many terms? "))

# Call the function
fibonacci(num_terms)
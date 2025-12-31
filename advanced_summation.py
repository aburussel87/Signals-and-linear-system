def sum(numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total

def odd_numbers(max_value):
    numbers = []
    for i in range(1, max_value + 1):
        if i % 2 != 0:
            numbers.append(i)
    return numbers

def even_numbers(max_value):
    numbers = []
    for i in range(1, max_value + 1):
        if i % 2 == 0:
            numbers.append(i)
    return numbers

def numbers_divisible_by(max_value, divisor):
    numbers = []
    for i in range(1, max_value + 1):
        if i % divisor == 0:
            numbers.append(i)
    return numbers

def numbers_not_divisible_by(max_value, divisor):
    numbers = []
    for i in range(1, max_value + 1):
        if i % divisor != 0:
            numbers.append(i)
    return numbers

def is_prime(n):
    if n == 1:
        return False
    if n == 2:
        return True
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def prime_numbers(max_value):
    numbers = []
    for i in range(1, max_value + 1):
        if is_prime(i):
            numbers.append(i)
    return numbers

def get_positive_integers(prompt):
    while True:
        value = input(prompt)
        if value.isdigit() and int(value) > 0:
            return int(value)
        else:
            print("Invalid Input. Please enter a non-zero positive integer.")


# ----------------------------------------------------------
# TODO:  – COMPLETE THE MAIN PROGRAM BELOW
#
# 1. Display a menu with the 6 options:
#    - Sum of odd numbers
#    - Sum of even numbers
#    - Sum divisible by a number
#    - Sum except divisible by a number
#    - Sum of prime numbers
#    - Quit
#
# 2. Take user choice (validate it).
#
# 3. For each valid choice:
#       - Ask for max value (use get_positive_integers)
#       - If needed, ask for divisor (must be non-zero)
#       - Call the correct function from above
#       - Print the numbers added (comma separated)
#       - Print the total using sum(numbers)
#
# 4. Loop until the user types 'quit'.
#
# Write your main() function here and call it at the end.
# ----------------------------------------------------------

# Example structure to start with:
#
# def main():
#     print("=== Welcome to the Advanced Summation Program ===")
#     while True:
#         # show menu
#         # take choice
#         # handle each option
#         # break on 'quit'
#
# main()

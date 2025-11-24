def is_prime(n):
    """Check if a number is prime."""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def check_goldbach(number):
    """
    Check if a number can be expressed as a sum of two prime numbers.
    Print all such combinations only once.
    """
    found = False
    for i in range(2, number // 2 + 1):
        j = number - i
        if is_prime(i) and is_prime(j) and i <= j:
            print(f"{number} = {i} + {j}")
            found = True

    if not found:
        print(f"No two prime numbers sum up to {number}.")

def main():
    while True:
        user_input = input("Enter an even number greater than 2: ")
        try:
            number = int(user_input)
            if number > 2 and number % 2 == 0:
                break
            else:
                print("Please enter an even number greater than 2.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

    check_goldbach(number)

if __name__ == "__main__":
    main()
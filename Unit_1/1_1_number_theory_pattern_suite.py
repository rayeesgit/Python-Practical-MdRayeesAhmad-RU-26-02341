# Name: Md Rayees Ahmad
# Roll Number: RU-26-02341
# Unit: Unit 1 - Python Fundamentals, Strings & Tuples
# Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite


def get_valid_int(prompt: str, min_val: int | None = None) -> int:
    """Safely read and explicitly cast user input to an integer."""
    while True:
        raw = input(prompt).strip()
        try:
            num = int(raw)
        except ValueError:
            print("Invalid input! Please enter a valid integer.")
            continue
        if min_val is not None and num < min_val:
            print(f"Please enter an integer >= {min_val}.")
            continue
        return num


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def prime_factors(n: int) -> list[int]:
    factors = []
    d = 2
    temp = n
    while d * d <= temp:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    if temp > 1:
        factors.append(temp)
    return factors


def is_armstrong(n: int) -> bool:
    if n < 0:
        return False
    digits = str(n)
    power = len(digits)
    return sum(int(ch) ** power for ch in digits) == n


def is_palindrome(n: int) -> bool:
    s = str(abs(n))
    return n >= 0 and s == s[::-1]


def compute_gcd(a: int, b: int) -> int:
    x, y = abs(a), abs(b)
    while y != 0:
        x, y = y, x % y
    return x


def compute_lcm(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // compute_gcd(a, b)


def print_numeric_pyramid(rows: int) -> None:
    print(f"\nNumeric Pyramid ({rows} rows):")
    for i in range(1, rows + 1):
        print("  " * (rows - i), end="")
        for j in range(1, i + 1):
            print(f"{j} ", end="")
        for j in range(i - 1, 0, -1):
            print(f"{j} ", end="")
        print()


def main() -> None:
    while True:
        print("\n=== Number Theory & Pattern Suite ===")
        print("1. Prime Factors & Prime Check")
        print("2. Armstrong & Palindrome Verification")
        print("3. GCD & LCM Calculation")
        print("4. Numeric Pyramid Pattern")
        print("5. Future Advanced Module (Coming Soon)")
        print("0. Exit")

        choice = input("Enter your choice (0-5): ").strip()

        if choice == "1":
            n = get_valid_int("Enter a positive integer: ", min_val=1)
            print(f"Prime Check: {n} is {'PRIME' if is_prime(n) else 'NOT prime'}.")
            factors = prime_factors(n)
            print(f"Prime Factors of {n}: {factors if factors else 'None (1 has no prime factors)'}")

        elif choice == "2":
            n = get_valid_int("Enter a non-negative integer: ", min_val=0)
            print(f"Armstrong Number: {'Yes' if is_armstrong(n) else 'No'}")
            print(f"Palindrome Number: {'Yes' if is_palindrome(n) else 'No'}")

        elif choice == "3":
            a = get_valid_int("Enter first integer: ")
            b = get_valid_int("Enter second integer: ")
            print(f"GCD({a}, {b}) = {compute_gcd(a, b)}")
            print(f"LCM({a}, {b}) = {compute_lcm(a, b)}")

        elif choice == "4":
            rows = get_valid_int("Enter number of rows (1-15): ", min_val=1)
            if rows > 15:
                print("Capping pyramid at 15 rows for readability.")
                rows = 15
            print_numeric_pyramid(rows)

        elif choice == "5":
            # Placeholder for a future feature as required by the problem statement
            pass
            print("This option is reserved for future enhancement.")

        elif choice == "0":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice! Please select an option from 0 to 5.")
            continue


if __name__ == "__main__":
    main()

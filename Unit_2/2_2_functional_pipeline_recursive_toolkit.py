# Name: Md Rayees Ahmad
# Roll Number: RU-26-02341
# Unit: Unit 2 - Python Collections, Modules & Functions
# Question Number: 2.2 - Functional Data Pipeline & Recursive Toolkit

TOTAL_OPERATIONS = 0  # Global counter tracking total operations executed


def record_operation(label: str = "General Operation", verbose: bool = False) -> None:
    """Demonstrates default args, keyword args, and global vs. local scope."""
    global TOTAL_OPERATIONS
    local_step = 1
    TOTAL_OPERATIONS += local_step
    if verbose:
        print(f"[LOG] {label} | Total operations so far: {TOTAL_OPERATIONS}")


def fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(arr: list[int]) -> int:
    if not arr:
        return 0
    return arr[0] + recursive_sum(arr[1:])


def binary_search(arr: list[int], target: int, low: int = 0, high: int | None = None) -> int:
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    if target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)
    return binary_search(arr, target, mid + 1, high)


def run_data_pipeline(numbers: list[int], discount_rate: float = 0.10) -> dict:
    """Clean negatives, extract evens, and compute discounted & squared values."""
    non_negative = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * (1 - discount_rate), 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    record_operation(label="Functional Data Pipeline", verbose=True)
    return {
        "cleaned_non_negative": non_negative,
        "even_numbers": evens,
        "discounted_evens": discounted,
        "squared_evens": squared,
    }


def main() -> None:
    while True:
        print("\n=== Functional Data Pipeline & Recursive Toolkit ===")
        print("1. Recursive Fibonacci Sequence")
        print("2. Recursive Factorial")
        print("3. Recursive List Sum")
        print("4. Recursive Binary Search")
        print("5. Functional Data Transformation Pipeline (lambda/filter/map)")
        print("6. Show Total Operations Executed")
        print("0. Exit")

        choice = input("Enter choice (0-6): ").strip()

        if choice == "1":
            terms = int(input("Enter number of terms (1-20): ").strip())
            seq = [fibonacci(i) for i in range(max(0, min(terms, 20)))]
            record_operation(label="Fibonacci", verbose=True)
            print("Fibonacci Sequence:", seq)

        elif choice == "2":
            n = int(input("Enter a non-negative integer: ").strip())
            if n < 0:
                print("Factorial is not defined for negative numbers.")
            else:
                record_operation(label="Factorial", verbose=True)
                print(f"{n}! = {factorial(n)}")

        elif choice == "3":
            arr = [int(x) for x in input("Enter space-separated integers: ").split()]
            record_operation(label="Recursive Sum", verbose=True)
            print(f"Recursive Sum = {recursive_sum(arr)}")

        elif choice == "4":
            arr = sorted(int(x) for x in input("Enter space-separated integers: ").split())
            target = int(input("Enter target value to search: ").strip())
            idx = binary_search(arr, target)
            record_operation(label="Binary Search", verbose=True)
            print(f"Sorted List: {arr}")
            print(f"Target {target} found at index {idx}." if idx != -1 else f"Target {target} not found.")

        elif choice == "5":
            nums = [int(x) for x in input("Enter space-separated integers (can include negatives): ").split()]
            rate = float(input("Enter discount rate (e.g. 0.15 for 15%): ").strip())
            result = run_data_pipeline(nums, discount_rate=rate)
            for k, v in result.items():
                print(f"  {k}: {v}")

        elif choice == "6":
            print(f"Total operations executed (global counter): {TOTAL_OPERATIONS}")

        elif choice == "0":
            print(f"Exiting. Total operations performed: {TOTAL_OPERATIONS}")
            break

        else:
            print("Invalid choice! Please enter 0-6.")


if __name__ == "__main__":
    main()

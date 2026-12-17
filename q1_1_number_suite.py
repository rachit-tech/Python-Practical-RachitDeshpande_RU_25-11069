# Name: Rachit | Roll No: <YourRollNo> | Unit: 1 | Question: 1.1
# Menu-driven Number Theory & Pattern Suite

def get_int(prompt):
    """Read a positive integer with explicit type casting and validation."""
    while True:
        raw = input(prompt)
        try:
            value = int(raw)
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if value <= 0:
            print("  Please enter a number greater than 0.")
            continue
        return value

def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def option_prime():
    n = get_int("Enter a number: ")
    f = prime_factors(n)
    print(f"Prime factors of {n}: {f if n > 1 else 'none'}")
    print(f"{n} is {'a prime' if n > 1 and f == [n] else 'not a prime'} number")

def option_arm_pal():
    n = get_int("Enter a number: ")
    digits = str(n)
    total = sum(int(d) ** len(digits) for d in digits)
    print(f"{n} is {'an Armstrong' if total == n else 'not an Armstrong'} number")
    print(f"{n} is {'a Palindrome' if digits == digits[::-1] else 'not a Palindrome'}")

def option_gcd_lcm():
    a = get_int("Enter first number: ")
    b = get_int("Enter second number: ")
    x, y = a, b
    while y:
        x, y = y, x % y
    print(f"GCD = {x}, LCM = {a * b // x}")

def option_pyramid():
    rows = get_int("Number of rows: ")
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

def main():
    while True:
        print("\n===== Number Theory & Pattern Suite =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome")
        print("3. GCD / LCM")
        print("4. Numeric pyramid")
        print("5. Coming soon")
        print("0. Exit")
        choice = input("Choose: ").strip()
        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("  Invalid choice, try again.")
            continue                      # re-prompt
        if choice == "0":
            print("Goodbye!")
            break                         # exit
        elif choice == "1":
            option_prime()
        elif choice == "2":
            option_arm_pal()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        else:
            pass                          # placeholder for a future option
            print("  This option is reserved for a future update.")

if __name__ == "__main__":
    main()

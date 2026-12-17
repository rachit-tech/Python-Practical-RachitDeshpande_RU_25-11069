# Name: Rachit | Roll No: <YourRollNo> | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger
import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []
stats = {"attempts": 0, "success": 0}

def read_num(prompt):
    return float(input(prompt))          # raises ValueError on bad input

OPS = {
    "1": "add", "2": "subtract", "3": "multiply", "4": "divide", "5": "power",
    "6": "sqrt", "7": "log", "8": "sin", "9": "cos", "10": "tan",
}

def calculate(op):
    stats["attempts"] += 1
    try:
        if op in {"1", "2", "3", "4", "5"}:
            a, b = read_num("First number: "), read_num("Second number: ")
            if op == "1": result, expr = a + b, f"{a} + {b}"
            elif op == "2": result, expr = a - b, f"{a} - {b}"
            elif op == "3": result, expr = a * b, f"{a} * {b}"
            elif op == "4": result, expr = a / b, f"{a} / {b}"
            else: result, expr = math.pow(a, b), f"{a} ^ {b}"
        else:
            a = read_num("Number: ")
            if op == "6":
                if a < 0:
                    raise NegativeSqrtError("Cannot take square root of a negative number")
                result, expr = math.sqrt(a), f"sqrt({a})"
            elif op == "7": result, expr = math.log(a), f"ln({a})"
            elif op == "8": result, expr = math.sin(math.radians(a)), f"sin({a} deg)"
            elif op == "9": result, expr = math.cos(math.radians(a)), f"cos({a} deg)"
            else: result, expr = math.tan(math.radians(a)), f"tan({a} deg)"
    except ValueError as e:
        print("  ValueError:", e)
    except ZeroDivisionError:
        print("  ZeroDivisionError: cannot divide by zero")
    except OverflowError:
        print("  OverflowError: result too large")
    except NegativeSqrtError as e:
        print("  NegativeSqrtError:", e)
    else:
        stats["success"] += 1
        history.append({"expr": expr, "result": result})
        print(f"  {expr} = {result:.6g}")
    finally:
        print(f"  [Audit] attempts={stats['attempts']} successful={stats['success']} "
              f"failed={stats['attempts'] - stats['success']}")

def main():
    while True:
        print("\n1.Add 2.Sub 3.Mul 4.Div 5.Power 6.Sqrt 7.Log 8.Sin 9.Cos 10.Tan 11.History 0.Exit")
        ch = input("Choose: ").strip()
        if ch == "0":
            break
        elif ch == "11":
            for i, h in enumerate(history, 1):
                print(f"  {i}. {h['expr']} = {h['result']:.6g}")
            if not history:
                print("  No history yet.")
        elif ch in OPS:
            calculate(ch)
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()

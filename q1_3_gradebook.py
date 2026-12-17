# Name: Rachit | Roll No: <YourRollNo> | Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics (nested tuples)

PASS_MARK = 40

def grade(pct):
    if pct >= 90: return "A"
    if pct >= 75: return "B"
    if pct >= 60: return "C"
    if pct >= PASS_MARK: return "D"
    return "F"

def read_int(prompt, lo, hi):
    while True:
        try:
            v = int(input(prompt))
            if lo <= v <= hi:
                return v
        except ValueError:
            pass
        print(f"  Enter a whole number between {lo} and {hi}.")

def main():
    n = read_int("Number of students: ", 1, 500)
    records = []
    for i in range(1, n + 1):
        print(f"--- Student {i} ---")
        roll = read_int("Roll no: ", 1, 10**9)
        name = input("Name: ").strip() or f"Student{i}"
        marks = tuple(read_int(f"Marks in subject {k} (0-100): ", 0, 100) for k in range(1, 5))
        records.append((roll, name, marks))
    students = tuple(records)          # tuple of (roll_no, name, (m1..m4))

    results = []
    for roll, name, (m1, m2, m3, m4) in students:   # tuple unpacking
        total = m1 + m2 + m3 + m4
        pct = total / 4
        results.append((roll, name, (m1, m2, m3, m4), total, pct, grade(pct)))
    results = tuple(results)

    print(f"\n{'Roll':<6}{'Name':<15}{'Total':>6}{'%':>8}{'Grade':>7}")
    print("-" * 42)
    for roll, name, _, total, pct, g in results:
        print(f"{roll:<6}{name:<15}{total:>6}{pct:>8.2f}{g:>7}")

    topper = max(results, key=lambda r: r[4])
    lowest = min(results, key=lambda r: r[4])
    print(f"\nClass topper : {topper[1]} ({topper[4]:.2f}%)")
    print(f"Lowest scorer: {lowest[1]} ({lowest[4]:.2f}%)")

    print("\nSubject-wise averages:")
    for s in range(4):
        avg = sum(st[2][s] for st in students) / n
        print(f"  Subject {s + 1}: {avg:.2f}")

    all_pass = 0
    for _, _, marks in students:
        if all(m >= PASS_MARK for m in marks):
            all_pass += 1
    print(f"\nStudents passing all subjects: {all_pass}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[4], reverse=True))
    print("Ranked names:", ranked)

if __name__ == "__main__":
    main()

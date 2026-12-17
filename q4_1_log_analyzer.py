# Name: Rachit | Roll No: <YourRollNo> | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator
import random
import re
from collections import Counter
from datetime import datetime, timedelta

LOG, REPORT, AUDIT = "server.log", "report.txt", "audit.txt"

MESSAGES = {
    "INFO": ["User login successful", "Request served", "Cache refreshed", "Backup completed"],
    "WARNING": ["Disk usage high", "Slow response detected", "Retry attempt started"],
    "ERROR": ["Database connection failed", "Request timeout", "Service crashed unexpectedly"],
}

def generate_log(n=24):
    random.seed(7)
    t = datetime(2026, 12, 1, 8, 0, 0)
    with open(LOG, "w") as f:                       # write mode
        for _ in range(n):
            t += timedelta(minutes=random.randint(1, 20))
            level = random.choices(list(MESSAGES), weights=[5, 3, 2])[0]
            f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(MESSAGES[level])}\n")

def analyze():
    lines = words = chars = 0
    levels = Counter()
    word_counter = Counter()
    with open(LOG, "r") as f:                       # read mode
        for line in f:
            lines += 1
            chars += len(line)
            words += len(line.split())
            parts = line.split(maxsplit=3)
            levels[parts[2]] += 1
            word_counter.update(w.lower() for w in re.findall(r"[A-Za-z]+", parts[3]))
    return lines, words, chars, levels, word_counter.most_common(5)

def main():
    generate_log()
    lines, words, chars, levels, top5 = analyze()
    with open(REPORT, "w") as f:
        f.write("SERVER LOG REPORT\n" + "=" * 30 + "\n")
        f.write(f"Total lines     : {lines}\nTotal words     : {words}\nTotal characters: {chars}\n\n")
        f.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels[lvl]}\n")
        f.write("\nTop 5 words in messages:\n")
        for w, c in top5:
            f.write(f"  {w:<12} {c}\n")
    with open(AUDIT, "a") as f:                     # append mode
        f.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")
    with open(REPORT) as f:
        print(f.read())
    print(f"Files written: {LOG}, {REPORT}, {AUDIT}")

if __name__ == "__main__":
    main()

# Name: Rachit | Roll No: <YourRollNo> | Unit: 3 | Question: 3.2
# University Employee & Payroll System (Inheritance + Polymorphism)

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name = emp_id, name
        self.department, self.base_salary = department, base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<6}{self.name:<14}{self.department:<12}"
                f"{type(self).__name__:<18}{self.calculate_salary():>12,.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = 1.0 if self.attendance_pct >= 75 else self.attendance_pct / 100
        return self.base_salary * factor

def main():
    staff = [
        FullTimeEmployee("E101", "Asha Rao", "CSE", 60000, 20, 10, 5000),
        FullTimeEmployee("E102", "Vikram Shah", "Maths", 55000, 18, 8, 3000),
        PartTimeEmployee("E201", "Neha Jain", "Physics", 800, 60),
        PartTimeEmployee("E202", "Sameer Khan", "CSE", 750, 45),
        Intern("E301", "Rohan Das", "CSE", 12000, 90),
        Intern("E302", "Meera Nair", "Admin", 10000, 60),
    ]
    print("MONTHLY PAYROLL REPORT")
    print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<18}{'Salary':>12}")
    print("-" * 62)
    total = 0
    for e in staff:                      # polymorphic call
        print(e.display_info())
        total += e.calculate_salary()
    print("-" * 62)
    print(f"{'TOTAL EXPENDITURE':<44}{total:>18,.2f}")

if __name__ == "__main__":
    main()

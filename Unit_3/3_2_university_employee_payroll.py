# Name: Md Rayees Ahmad
# Roll Number: RU-26-02341
# Unit: Unit 3 - Object-Oriented Programming in Python
# Question Number: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id: str, name: str, department: str, base_salary: float):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self) -> float:
        return self.base_salary

    def display_info(self) -> str:
        return (
            f"[{self.emp_id}] {self.name} ({self.department}) | "
            f"Monthly Pay: Rs. {self.calculate_salary():,.2f}"
        )


class FullTimeEmployee(Employee):
    def __init__(self, emp_id: str, name: str, department: str, base_salary: float, hra: float, da: float, bonus: float = 0.0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self) -> float:
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self) -> str:
        return f"Full-Time | {super().display_info()} (Base={self.base_salary:,.0f}, HRA={self.hra:,.0f}, DA={self.da:,.0f}, Bonus={self.bonus:,.0f})"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id: str, name: str, department: str, hourly_rate: float, hours_worked: float):
        super().__init__(emp_id, name, department, 0.0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self) -> float:
        return self.hourly_rate * self.hours_worked

    def display_info(self) -> str:
        return f"Part-Time | {super().display_info()} ({self.hours_worked} hrs @ Rs. {self.hourly_rate:,.2f}/hr)"


class Intern(Employee):
    def __init__(self, emp_id: str, name: str, department: str, stipend: float, attendance_factor: float):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = max(0.0, min(1.0, attendance_factor))

    def calculate_salary(self) -> float:
        return round(self.base_salary * self.attendance_factor, 2)

    def display_info(self) -> str:
        return f"Intern    | {super().display_info()} (Stipend={self.base_salary:,.0f} x {self.attendance_factor * 100:.0f}%)"


def generate_payroll_report(employees: list[Employee]) -> None:
    print("=" * 90)
    print("                  RISU MONTHLY POLYMORPHIC PAYROLL REPORT")
    print("=" * 90)
    total_expenditure = 0.0
    for emp in employees:
        print(emp.display_info())
        total_expenditure += emp.calculate_salary()
    print("-" * 90)
    print(f"Total Employees   : {len(employees)}")
    print(f"Total Expenditure : Rs. {total_expenditure:,.2f}")
    print("=" * 90)


def main() -> None:
    staff: list[Employee] = [
        FullTimeEmployee("E101", "Dr. Ananya Sharma", "CSE", 65000, 15000, 10000, 5000),
        FullTimeEmployee("E102", "Prof. Rajesh Verma", "Data Science", 60000, 14000, 9000, 3500),
        PartTimeEmployee("E201", "Neha Kulkarni", "Mathematics", 750, 48),
        PartTimeEmployee("E202", "Arjun Patel", "Robotics Lab", 600, 40),
        Intern("E301", "Md Rayees Ahmad", "AI & Robotics", 15000, 0.95),
        Intern("E302", "Muskan Kumari", "Data Science", 15000, 0.90),
    ]
    generate_payroll_report(staff)


if __name__ == "__main__":
    main()

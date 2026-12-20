# Name: Anushka Saraf
# Roll Number: 10260
# Unit: 3
# Question Number: 3.2
# University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | Department: {self.department}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = float(hra), float(da), float(bonus)

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = float(hourly_rate), float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = float(stipend), float(attendance_factor)

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

def main():
    employees = [
        FullTimeEmployee("E101", "Aarav", "IT", 30000, 8000, 4000, 3000),
        PartTimeEmployee("E102", "Diya", "HR", 500, 40),
        Intern("E103", "Kabir", "IT", 12000, 0.90),
    ]

    print("===== MONTHLY PAYROLL REPORT =====")
    total_expenditure = 0
    for employee in employees:
        employee.display_info()
        salary = employee.calculate_salary()  # Polymorphism: same method, different result.
        print(f"Monthly salary: Rs. {salary:.2f}\n")
        total_expenditure += salary

    print(f"Total monthly expenditure: Rs. {total_expenditure:.2f}")

if __name__ == "__main__":
    main()

from abc import ABC, abstractmethod

# Employee base class
class Employee(ABC):
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    @abstractmethod
    def calculate_pay(self):
        pass

# SalariedEmployee subclass
class SalariedEmployee(Employee):
    def __init__(self, name, emp_id, monthly_salary):
        super().__init__(name, emp_id)
        self.monthly_salary = monthly_salary

    def calculate_pay(self):
        return self.monthly_salary

# HourlyEmployee subclass
class HourlyEmployee(Employee):
    def __init__(self, name, emp_id, hourly_rate, hours_worked):
        super().__init__(name, emp_id)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_pay(self):
        return self.hourly_rate * self.hours_worked

# Payroll class
class Payroll:
    def __init__(self, employees):
        self.employees = employees

    def calculate_total_payroll(self):
        total = 0
        for emp in self.employees:
            total += emp.calculate_pay()
        return total


if __name__ == "__main__":
    e1 = SalariedEmployee("Alice", 1, 5000)        # Monthly salary
    e2 = HourlyEmployee("Bob", 2, 20, 120)         # 20/hour * 120 hours
    payroll = Payroll([e1, e2])

    print("Total Payroll:", payroll.calculate_total_payroll())
 
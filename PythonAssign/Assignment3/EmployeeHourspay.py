class Employee:
    def __init__(self, id, first_name, last_name, hours_worked, pay_rate, overtime_rate):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.hours_worked = hours_worked
        self.pay_rate = pay_rate
        self.overtime_rate = overtime_rate

    def base_pay(self):
        return min(self.hours_worked, 40) * self.pay_rate

    def overtime_pay(self):
        if self.hours_worked > 40:
            overtime_hours = self.hours_worked - 40
            return overtime_hours * self.pay_rate * self.overtime_rate
        else:
            return 0

    def total_pay(self):
        return self.base_pay() + self.overtime_pay()

    def __str__(self):
        return f"{self.id}, {self.last_name}, ${self.base_pay()}, ${self.overtime_pay()}, ${self.total_pay():.2f}"

    def __repr__(self):
        return f"({self})"



# Read data from file and create Employee objects
def read_employee_data(file_name):
    employees = []
    with open(file_name, 'r') as file:
        for line in file:
            id, first_name, last_name, _, hours_worked, pay_rate, overtime_rate = line.strip().split('\t')
            employee = Employee(int(id), first_name, last_name, float(hours_worked), float(pay_rate), float(overtime_rate))
            print(employee)
            employees.append(employee)
    return employees

# Sort employees by last name
def employee_name_list (employees):
    return  sorted(employees, key=lambda x: x.last_name)
    

# Write employee data to output file
def write_employee_data(file_name, employees):
    with open(file_name, 'w') as file:
        for employee in employees:
            file.write(str(employee) + '\n')
    

# Example usage:
file_name = "B:\\DataStructure\\PythonAssign\\Assignment3\\EmployeeHours.txt"
output_file_name = "B:\\DataStructure\\PythonAssign\\Assignment3\\employee_pay.csv"

employees = read_employee_data(file_name)
sorted_employees = employee_name_list(employees)
print(sorted_employees)
write_employee_data(output_file_name, sorted_employees)
print("Successful outfile is there!!!!")
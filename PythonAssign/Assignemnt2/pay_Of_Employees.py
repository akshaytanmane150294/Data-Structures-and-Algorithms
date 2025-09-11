def compute_pay(hours_worked, pay_rate):
   
    if hours_worked <= 40:
        return hours_worked * pay_rate
    else:
        return 1.75 * pay_rate * hours_worked


def read_employee_data(file_name):
    
    employee_data = []
    with open(file_name, 'r') as file:
        for line in file:
            data = line.strip().split(',')
            first_name, last_name, employee_id, hours_worked, pay_rate = data
            hours_worked = float(hours_worked)
            pay_rate = float(pay_rate)
            pay = compute_pay(hours_worked, pay_rate)
            employee_data.append((employee_id, last_name, pay))
    return employee_data





def write_employee_pay(employee_data, output_file):

    with open(output_file, 'w') as file:
        file.write("Id,Last Name,Pay\n")
        for employee in employee_data:
            file.write(f"{employee[0]},{employee[1]},{employee[2]}\n")


def payOfEmployees():
    input_file = 'B:\\DataStructure\\PythonAssign\\Assignemnt2\\employee_data.txt'
    output_file = 'B:\\DataStructure\\PythonAssign\\Assignemnt2\\employee_pay.csv'

    employee_data = read_employee_data(input_file)
    write_employee_pay(employee_data, output_file)
    print("Employee pay computed and stored successfully!")

payOfEmployees()

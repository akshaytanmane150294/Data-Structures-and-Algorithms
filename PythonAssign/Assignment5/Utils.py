from Student import Student

def read_data(file_name):
    SD = {}  # Student dictionary
    with open(file_name, 'r') as file:
        for line in file:
            line = line.strip('\n')
            parts = line.split(',')  # Assuming data is comma-separated
            s1 = Student(id=int(parts[0]), first_name=parts[1], last_name=parts[2],
                         major=parts[3], credit_hours_completed=int(parts[4]),
                         gpa=float(parts[5]))
            SD[s1.id] = s1  # Key is id, and the value is the student object
    return SD
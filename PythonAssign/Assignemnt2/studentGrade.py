def grades_for_students(score):
   
    if score >= 90:
        return 'A'
    elif 85 <= score < 90:
        return 'A-'
    elif 80 <= score < 85:
        return 'B+'
    elif 70 <= score < 80:
        return 'B'
    elif 60 <= score < 70:
        return 'C'
    elif 50 <= score < 60:
        return 'D'
    else:
        return 'F'

def compute_grade(test1, test2, final):
    
    test1_weight = 0.3
    test2_weight = 0.3
    final_weight = 0.4

    total_score = (test1 * test1_weight) + (test2 * test2_weight) + (final * final_weight)
    return grades_for_students(total_score)


def read_Student_data(file_name):
    
    student_data = []
    with open(file_name, 'r') as file:
        for line in file:
            data = line.strip().split(',')
            first_name, last_name, student_id, test1, test2, final = data
            test1 = float(test1)
            test2 = float(test2)
            final = float(final)
            grade = compute_grade(test1, test2, final)
            student_data.append((student_id, last_name, grade))
    return student_data


def write_student_grades(student_data, output_file):
   
    with open(output_file, 'w') as file:
        file.write("Id,Last Name,Grade\n")
        for student in student_data:
            file.write(f"{student[0]},{student[1]},{student[2]}\n")


def StudentsIdGradeMain():
    """
    Main function to run the program.
    """
    input_file = 'B:\\DataStructure\\PythonAssign\\Assignemnt2\\student_data.txt'
    output_file = 'B:\\DataStructure\\PythonAssign\\Assignemnt2\\student_grades.csv'

    student_data = read_Student_data(input_file)
    write_student_grades(student_data, output_file)
    print("Grades computed and stored successfully!")

StudentsIdGradeMain()

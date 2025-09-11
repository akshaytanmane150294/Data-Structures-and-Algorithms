from Student import Student
import Utils



file_name = 'B:\\DataStructure\\PythonAssign\\Assignment5\\StudentData.txt'
SD = Utils.read_data(file_name)

menu = """ 
    Option 1: Search student by id (e.g., 1-29347)
    Option 2: Search student by last name (e.g., 2-Baker)
    Option 3: Search student by first name (e.g., 3-Bill)
    Option 4: List students with hours completed > number (e.g., 4-50)
    Option 5: List students greater than given gpa (e.g., 5-3.2)
    Option 0: Quit 
    """

option = -1
while option != '0':
    print(menu)
    option = input('Please choose an option: ')
    parts = option.split('-')

    if option == '0':
        print("Exiting program.")
        break
    elif parts[0] == '1':
        try:
            st = SD[int(parts[1])]  # Lookup by id as the key in dictionary
            print(st)
        except KeyError:
            print(f'Student with id={parts[1]} does not exist')
    elif parts[0] == '2':
        st = [x for x in SD.values() if x.last_name.lower() == parts[1].lower()]
        print(st)
    elif parts[0] == '3':
        st = [x for x in SD.values() if x.first_name.lower() == parts[1].lower()]
        print(st)
    elif parts[0] == '4':
        st = [x for x in SD.values() if x.credit_hours_completed > int(parts[1])]
        st.sort(key=lambda x: x.credit_hours_completed)
        print(st)
    elif parts[0] == '5':
        gpa = float(parts[1])
        st = [x for x in SD.values() if x.gpa > gpa]
        st.sort(key=lambda x: x.gpa)
        print(st)
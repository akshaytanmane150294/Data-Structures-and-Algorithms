from Student import Student
import Utils

def main():
    file_name = 'StudentData.txt'
    SD = Utils.read_data(file_name)

    menu = """  option 1: search student by id (e.g., 1-29347)
                option 2: search student by last_name (e.g., 2-Baker)
                option 3: search student by first name(e.g., 3-Bill)
                option 4: list students with hours completed > number(e.g., 4-50)
                option 5: list students greater than given gpa (e.g.,5-3.2)
                option 0: quit """
    option = -1

    while option != 0:
        print(menu)
        option = input('please choose an option: ')
        parts = option.split('-')

        if option == '0':
            break
        elif parts[0] == '1':
            try:
                st = SD[int(parts[1])] # lookup by id as the key in dictonary
                print(st)
            except KeyError:
                print('student with id=',parts[1], ' does not exist')
        elif parts[0] == '2':
            try:
                st = [x for x in SD.values() if x.last_name==parts[1]] # lookup student by lastname
                print(st)
            except KeyError:
                print('student with last name=',parts[1], ' does not exist')
        elif parts[0] == '3':
            try:
                st = [x for x in SD.values() if x.first_name==parts[1]] # lookup student by firstname
                print(st)
            except KeyError:
                print('student with first name=',parts[1], ' does not exist')
        elif parts[0] == '4':
            try:
                st = [x for x in SD.values() if x.credit_hours_completed > int(parts[1])]  # lookup student by firstname
                st.sort(key=lambda x: x.credit_hours_completed)
                print(st)
            except KeyError:
                print('no students found with credit_hours_completed > ',parts[1], 'does not exist')
        elif parts[0] == '5':
            try:
                gpa = float(parts[1])
                st = list(filter(lambda x: x.gpa > gpa, SD.values()))
                st.sort(key=lambda x: x.gpa)
                print(st)
            except KeyError:
                print('---error---')
    print('done..')



if __name__ == "__main__":
    main()
# Operations Menu Project -> PUCPR - Gustavo Henrique Dambros Teixeira
# WEEK 8 SUMMATIVE ACTIVITY - Winter 2024 (Final Version)

import os
import json

def read_json(file_path):
    """
    Reads a JSON file and returns its content.

    :param file_path: Path of the .json file to be read.
    :return: File content or an empty list if the file doesn't exist.
    """
    try:
        with open(file_path, "r", encoding='utf-8') as file:
            read_list = json.load(file)
        return read_list
    except FileNotFoundError:
        return []
    
def write_json(file_path, object_list):
    """
    Writes a list of objects to a JSON file.

    :param file_path: Path of the .json file.
    :param object_list: List containing the data to be written.
    """
    with open(file_path, "w", encoding='utf-8') as f:
        json.dump(object_list, f, ensure_ascii=False, indent=4) # Added indent=4 for better JSON readability
    return None
    
def add_object(file_path, object_type):
    """
    Adds a new record (student, teacher, or subject).

    Validates duplicated code, allows canceling the operation,
    requests the data, and saves the new record to the JSON file.

    :param file_path: Path to the .json file of the object type.
    :param object_type: Type of the object ("student", "teacher", or "subject").
    """
    read_list = read_json(file_path)

    while True:
        while True:
            try:
                print(" ")
                code = int(input(f"Enter the code for the {object_type} (or 0 to cancel): ")) # MUST BE AN INTEGER.
                if code == 0:
                    print(" ")
                    print(f"*** Registration canceled. Returning to the {object_type} menu. ***")
                    return
                existing_code = False
                print(" ")
                for obj in read_list:
                    if obj[f"{object_type}_code"] == code:
                        print(f"*** Code already registered for this {object_type} ***")
                        existing_code = True
                        break

                if existing_code:
                    continue # RESTARTS THE LOOP IF THE CODE ALREADY EXISTS.
                break # EXITS THE LOOP IF THE CODE IS NEW.

            except ValueError:
                print(" ")
                print("*** Please enter a valid code. ***")

        name = input(f"Enter the {object_type}'s name (or '0' to CANCEL): ").upper() # UPPER MAKES IT ALL CAPS, LOOKS BETTER.
        if name == '0':
            print(" ")
            print(f"*** Registration canceled. Returning to the {object_type} menu. ***")
            return # IGNORES THE REST OF THE CODE AND RETURNS TO THE OBJECT MENU.

        cpf = None
        if object_type == "student" or object_type == "teacher": # ONLY ASKS FOR CPF IF IT'S A TEACHER OR STUDENT.
            cpf = input(f"Enter the {object_type}'s CPF (or '0' to CANCEL): ")
            if cpf == '0':
                print(" ")
                print(f"*** Registration canceled. Returning to the {object_type} menu. ***")
                return

        print(" ")
        print("--- PLEASE VERIFY THE ENTERED DATA ---")
        print(f"Code: {code}")
        print(f"Name: {name}")
        if cpf: # WILL ONLY SHOW THE CPF IF IT EXISTS.
            print(f"CPF: {cpf}")
        print(" ")

        while True:
            confirm = input("Is the data correct? (y/n or '0' to CANCEL): ").lower() # lower to prevent errors.
    
            if confirm == 'y': # HERE THE CODE WILL ADD THE NEW OBJECT:
                object_data = {
                    f"{object_type}_code": code,
                    f"{object_type}_name": name,
                }
                if cpf: # ADDS THE CPF IF IT EXISTS.
                    object_data["cpf"] = cpf

                read_list.append(object_data)
                write_json(file_path, read_list) # WRITES TO THE JSON FILE

                print(" ")
                print(f"*** {object_type.capitalize()} successfully added! ***")
                return
            elif confirm == 'n':
                print(" ")
                print("*** Restarting the registration process. ***")
                break # BREAK GOES BACK TO THE OTHER WHILE (RESTARTING THIS PART OF THE CODE THAT ADDS A NEW OBJECT)
            elif confirm == '0':
                print(" ")
                print(f"*** Registration canceled. Returning to the {object_type} menu. ***")
                return # RETURN EXITS THIS PART OF THE CODE AND GOES BACK TO THE OBJECT MENU.
            else:
                print(" ")
                print("*** Invalid option! Type 'y' for YES, 'n' for NO, or '0' to CANCEL. ***")
                # SINCE THERE IS NO BREAK OR RETURN HERE, IT STAYS IN THE LOOP UNTIL A VALID VALUE IS GIVEN.

    return None

def add_class_group(classes_file, teachers_file, subjects_file):
    """
    Adds a new class group to the system.

    Validates codes, confirms data, and saves the new class group to the JSON file.

    :param classes_file: Class groups file.
    :param teachers_file: Teachers file.
    :param subjects_file: Subjects file.
    """
    classes_list = read_json(classes_file)
    teachers_list = read_json(teachers_file)
    subjects_list = read_json(subjects_file)

    while True:
        try:
            class_code = int(input("Enter the class code (or 0 to cancel): "))
            if class_code == 0:
                    print(" ")
                    print("*** Registration canceled. Returning to the classes menu. ***")
                    return
            if any(cls['class_code'] == class_code for cls in classes_list):
                print("*** Code already registered for a class ***")
                continue
            break
        except ValueError:
            print("*** Please enter a valid code. ***")
            
    while True:
        try:
            teacher_code = int(input("Enter the teacher's code (or 0 to cancel): "))
            if teacher_code == 0:
                    print(" ")
                    print("*** Registration canceled. Returning to the classes menu. ***")
                    return
            
            found_teacher = None
            for teacher in teachers_list:
                if teacher['teacher_code'] == teacher_code:
                    found_teacher = teacher
                    break
            if not found_teacher:
                print("*** Teacher not found ***")
                continue

            teacher_name = found_teacher['teacher_name']
            break
        except ValueError:
            print("*** Please enter a valid code. ***")
            return
            
    while True:
        try:
            subject_code = int(input("Enter the subject code (or 0 to cancel): "))
            if subject_code == 0:
                    print(" ")
                    print("*** Registration canceled. Returning to the classes menu. ***")
                    return
            
            found_subject = None
            for subject in subjects_list:
                if subject['subject_code'] == subject_code:
                    found_subject = subject
                    break
            if not found_subject:
                print("*** Subject not found ***")
                continue

            subject_name = found_subject['subject_name']
            break
        except ValueError:
            print("*** Please enter a valid code. ***")
            return
        
    print(" ")
    print("--- PLEASE VERIFY THE ENTERED DATA ---")
    print(f"Class Code: {class_code}")
    print(f"Teacher Code: {teacher_code} | Name: {teacher_name}")
    print(f"Subject Code: {subject_code} | Name: {subject_name}")
    print(" ")

    while True:
            confirm = input("Is the data correct? (y/n or '0' to CANCEL): ").lower()

            if confirm == 'y':
                class_data = {
                    "class_code": class_code,
                    "teacher_code": teacher_code,
                    "teacher_name": teacher_name,
                    "subject_code": subject_code,
                    "subject_name": subject_name
                }

                classes_list.append(class_data)
                write_json(classes_file, classes_list)

                print(f"*** Class {class_code} successfully added! ***")
                break
            elif confirm == 'n':
                print(" ")
                print("*** Restarting the registration process. ***")
                break
            elif confirm == '0':
                print(" ")
                print("*** Registration canceled. Returning to the classes menu. ***")
                return
            else:
                print(" ")
                print("*** Invalid option! Type 'y' for YES, 'n' for NO, or '0' to CANCEL. ***")

    return None

def add_enrollment(enrollments_file, students_file, classes_file):
    """
    Adds an enrollment associating a student and a class.

    Validates existence, avoids duplication, and generates the next available code.

    :param enrollments_file: Enrollments file.
    :param students_file: Students file.
    :param classes_file: Classes file.
    """
    enrollments_list = read_json(enrollments_file)
    students_list = read_json(students_file)
    classes_list = read_json(classes_file)

    while True:
        try:
            print(" ")
            student_code = int(input("Enter the student's code to enroll (or 0 to cancel): "))
            if student_code == 0:
                    print(" ")
                    print("*** Registration canceled. Returning to the enrollments menu. ***")
                    return
            else:
                student_exists = any(student['student_code'] == student_code for student in students_list)
                if not student_exists:
                    print(" ")
                    print("*** Student not found ***")
                    continue
                break
        except ValueError:
            print(" ")
            print("*** Please enter a valid code. ***")

    while True:
        try:
            print(" ")
            class_code = int(input("Enter the class code (or 0 to cancel): "))
            if class_code == 0:
                    print(" ")
                    print("*** Registration canceled. Returning to the enrollments menu. ***")
                    return
            else:
                class_exists = any(cls['class_code'] == class_code for cls in classes_list)
                if not class_exists:
                    print(" ")
                    print("*** Class not found ***")
                    continue
                break
        except ValueError:
            print(" ")
            print("*** Invalid code. Please enter a valid numeric code ***")

    already_enrolled = False
    for enrollment in enrollments_list:
        if enrollment['student_code'] == student_code and enrollment['class_code'] == class_code:
            already_enrolled = True
            break

    if already_enrolled:
        print(" ")
        print("*** Student is already enrolled in this class ***")
        return
    
    if enrollments_list:
        last_enrollment_code = enrollments_list[-1]['enrollment_code']
        enrollment_code = last_enrollment_code + 1
    else:
        enrollment_code = 1

    new_enrollment = {
        "enrollment_code": enrollment_code,
        "student_code": student_code,
        "class_code": class_code,
    }

    enrollments_list.append(new_enrollment)
    write_json(enrollments_file, enrollments_list)

    print(" ")
    print(f"*** Enrollment {enrollment_code}: Student {student_code} successfully enrolled in class {class_code}! ***")

    return None

def menu_list(file_path, object_type):
    """
    Lists all records of a given type.

    :param file_path: .json file containing the records.
    :param object_type: Type of object to be listed.
    """
    read_list = read_json(file_path)

    if read_list: # THE CODE ONLY CONTINUES IF THE LIST VALUE IS TRUE (i.e., IF THERE IS SOMETHING INSIDE)
        print(" ")
        print(f"===== LIST OF {object_type.upper()}S =====")
        print(" ")
        for obj in read_list:
            for key, value in obj.items():
                print(f"{key}: {value}") # PRINTS EACH KEY AND ITS VALUES FROM THE OBJECT LIST.
            print(" ")

    else: # IF THE VALUE IS FALSE (NOTHING INSIDE)
        print(" ")
        print(f"*** No {object_type} registered. ***")

    return None

def menu_update(file_path, object_type):
    """
    Updates an existing record.

    Allows changing any field, except the code.

    :param file_path: File of the object to be updated.
    :param object_type: Object type.
    """
    read_list = read_json(file_path)

    if not read_list: # IF THE VALUE IS NOT TRUE:
        print(" ")
        print(f"*** No {object_type} registered to edit. ***")
        return # STOPS HERE AND DOESN'T EXECUTE THE REST OF THE CODE.
    
    # IF IT IS TRUE (THERE IS SOMETHING IN THE LIST), THE CODE CONTINUES.
    try: # TRY IS USED HERE TO PREVENT ERRORS, ALONG WITH EXCEPT.
        print(" ")
        code = int(input(f"Enter the code of the {object_type} to be edited (or 0 to cancel): "))
        if code == 0:
            return
    except ValueError:
        print(" ")
        print("*** Invalid code. ***")
        return
    
    found_object = None # WE LEAVE THE VARIABLE AS NONE TO ACT AS A VALIDATION GATE.
    for obj in read_list: # ITERATES THROUGH OBJECT BY OBJECT TO FIND THE CODE.
        if obj[f'{object_type}_code'] == code:  # IF THE CODE IS FOUND:
            found_object = obj # THE VARIABLE RECEIVES THIS OBJECT'S INFORMATION.
            break # BREAKS THE "FOR" LOOP AS SOON AS IT FINDS THE CODE, SINCE THERE'S ONLY 1 AND NO NEED TO CHECK THE REST.
    
    if found_object: # THE IF CREATES A TRUE/FALSE CONDITION; IF THE CODE IS FOUND, IT'S TRUE AND THE REST IS EXECUTED.
        print(" ")
        print(f"{object_type.capitalize()} found:")
        print(" ")
        for key, value in found_object.items():
            print(f"{key}: {value}")

        print(" ")
        for key in found_object:
            if key != f'{object_type}_code':
                new_value = input(f"Enter the new value for '{key}' (or press Enter to keep '{found_object[key]}'): ")
                if new_value: # IF A VALUE IS PROVIDED, UPDATES THE FIELD.
                    found_object[key] = new_value
        
        print(" ")
        print("*** The code cannot be changed. ***")

        write_json(file_path, read_list)

        print(" ")
        print(f"*** {object_type.capitalize()} successfully updated! ***")
    else:
        print(" ")
        print(f"*** {object_type.capitalize()} not found. ***")

    return None

def menu_delete(file_path, object_type):
    """
    Deletes a record based on the provided code.

    :param file_path: Object file.
    :param object_type: Type of record to be removed.
    """
    read_list = read_json(file_path)

    if not read_list:
        print(" ")
        print(f"*** No {object_type} registered to delete. ***")
        return
    try:
        print(" ")
        code = int(input(f"Enter the code of the {object_type} to be deleted (or 0 to cancel): "))
        if code == 0:
            return
    except ValueError:
        print(" ")
        print("*** Invalid code. ***")
        return
    
    found_object = None
    for obj in read_list:
        if obj[f'{object_type}_code'] == code:
            found_object = obj
            break

    if found_object:
        print(" ")
        print(f"{object_type.capitalize()} found:")
        print(" ")
        for key, value in found_object.items():
            print(f"{key}: {value}")

        while True:
            print(" ")
            delete_confirm = input("Are you sure you want to delete? y/n: ").lower()
            if delete_confirm == "y":

                read_list.remove(found_object)
                write_json(file_path, read_list)

                print(" ")
                print(f"*** {object_type.capitalize()} successfully deleted! ***")
                break
            if delete_confirm == "n":
                print(" ")
                print("*** Deletion canceled. ***")
                return
            else:
                print(" ")
                print("Invalid command, type 'y' for YES or 'n' for NO.")
    else:
        print(" ")
        print(f"*** {object_type.capitalize()} not found. ***")
    
    return None

def operations_menu():
    """
    Displays the operations menu (add, list, update, delete).

    :return: Option chosen by the user.
    """
    print(" ")
    print("(1) Add.")
    print("(2) List.")
    print("(3) Update.")
    print("(4) Delete.")
    print("(9) Return to main menu.")

    print(" ")
    return int(input("Enter the desired action: "))

def students_menu(file_path, object_type):
    """
    Displays the operations menu for students.

    :param file_path: Students .json file.
    :param object_type: Name of the object ("student").
    """
    while True:
        print(" ")
        print("***** [STUDENTS] OPERATIONS MENU *****")
        
        try:
            c_students = operations_menu()
            
            if c_students == 9:
                break
            elif c_students == 1:
                add_object(file_path, object_type)
            elif c_students == 2:
                menu_list(file_path, object_type)
            elif c_students == 3:
                menu_update(file_path, object_type)
            elif c_students == 4:
                menu_delete(file_path, object_type)
            else:
                print(" ")
                print("*** Please choose a valid option. ***")    

        except ValueError:
            print(" ")
            print("*** Please choose a valid option. ***")

    return None

def teachers_menu(file_path, object_type):
    """
    Displays the operations menu for teachers.

    :param file_path: Teachers .json file.
    :param object_type: Name of the object ("teacher").
    """
    while True:
        print(" ")
        print("***** [TEACHERS] OPERATIONS MENU *****")
        
        try:
            c_teachers = operations_menu()
            
            if c_teachers == 9:
                break
            elif c_teachers == 1:
                add_object(file_path, object_type)
            elif c_teachers == 2:
                menu_list(file_path, object_type)
            elif c_teachers == 3:
                menu_update(file_path, object_type)
            elif c_teachers == 4:
                menu_delete(file_path, object_type)
            else:
                print(" ")
                print("*** Please choose a valid option. ***")    

        except ValueError:
            print(" ")
            print("*** Please choose a valid option. ***")

    return None

def subjects_menu(file_path, object_type):
    """
    Displays the operations menu for subjects.

    :param file_path: Subjects .json file.
    :param object_type: Name of the object ("subject").
    """
    while True:
        print(" ")
        print("***** [SUBJECTS] OPERATIONS MENU *****")
        
        try:
            c_subjects = operations_menu()
            
            if c_subjects == 9:
                break
            elif c_subjects == 1:
                add_object(file_path, object_type)
            elif c_subjects == 2:
                menu_list(file_path, object_type)
            elif c_subjects == 3:
                menu_update(file_path, object_type)
            elif c_subjects == 4:
                menu_delete(file_path, object_type)
            else:
                print(" ")
                print("*** Please choose a valid option. ***")    

        except ValueError:
            print(" ")
            print("*** Please choose a valid option. ***")

    return None

def classes_menu(file_path, object_type, teachers_file, subjects_file):
    """
    Displays the operations menu for classes.

    :param file_path: Classes .json file.
    :param object_type: Name of the object ("class").
    :param teachers_file: Teachers .json file.
    :param subjects_file: Subjects .json file.
    """
    while True:
        print(" ")
        print("***** [CLASSES] OPERATIONS MENU *****")
        
        try:
            c_classes = operations_menu()
            
            if c_classes == 9:
                break
            elif c_classes == 1:
                add_class_group(file_path, teachers_file, subjects_file)
            elif c_classes == 2:
                menu_list(file_path, object_type)
            elif c_classes == 3:
                menu_update(file_path, object_type)
            elif c_classes == 4:
                menu_delete(file_path, object_type)
            else:
                print(" ")
                print("*** Please choose a valid option. ***")    

        except ValueError:
            print(" ")
            print("*** Please choose a valid option. ***")

def enrollments_menu(file_path, object_type, students_file, classes_file):
    """
    Displays the operations menu for enrollments.

    :param file_path: Enrollments .json file.
    :param object_type: Type of the object ("enrollment").
    :param students_file: Students file.
    :param classes_file: Classes file.
    """
    while True:
        print(" ")
        print("***** [ENROLLMENTS] OPERATIONS MENU *****")
        
        try:
            c_enrollments = operations_menu()
            
            if c_enrollments == 9:
                break
            elif c_enrollments == 1:
                add_enrollment(file_path, students_file, classes_file)
            elif c_enrollments == 2:
                menu_list(file_path, object_type)
            elif c_enrollments == 3:
                menu_update(file_path, object_type)
            elif c_enrollments == 4:
                menu_delete(file_path, object_type)
            else:
                print(" ")
                print("*** Please choose a valid option. ***")    

        except ValueError:
            print(" ")
            print("*** Please choose a valid option. ***")

    return None

def display_main_menu():
    """
    Displays the main system menu.

    :return: Option chosen by the user.
    """
    print(" ")
    print("(1) Manage Students.")
    print("(2) Manage Teachers.")
    print("(3) Manage Subjects.")
    print("(4) Manage Classes.")
    print("(5) Manage Enrollments.")
    print("(0) Exit.")

    print(" ")
    return int(input("Enter the desired option: "))

def main_menu(students_file, teachers_file, subjects_file, classes_file, enrollments_file):
    """
    Controls the main flow of the system, displaying the general menu and opening submenus.

    :param students_file: Students file.
    :param teachers_file: Teachers file.
    :param subjects_file: Subjects file.
    :param classes_file: Classes file.
    :param enrollments_file: Enrollments file.
    """

    while True:
        print(" ")
        print("===== MAIN MENU =====")
        
        try: 
            c_main = display_main_menu()

            if c_main == 0:
                print(" ")
                print("***** Program Terminated. *****")
                print(" ")
                break

            elif c_main == 1:
                students_menu(students_file, "student")
            elif c_main == 2:
                teachers_menu(teachers_file, "teacher")
            elif c_main == 3:
                subjects_menu(subjects_file, "subject")
            elif c_main == 4:
                classes_menu(classes_file, "class", teachers_file, subjects_file)
            elif c_main == 5:
                enrollments_menu(enrollments_file, "enrollment", students_file, classes_file)
            else:
                print(" ")
                print("*** Please select a valid number. ***")        

        except ValueError:
            print(" ")
            print("*** Please choose a valid option. ***")

    return None

BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # src folder
DATA_DIR = os.path.join(BASE_DIR, "..", "data")        # data folder

# Ensure the data directory exists
os.makedirs(DATA_DIR, exist_ok=True)

students_list_file = os.path.join(DATA_DIR, "students_list.json")
teachers_list_file = os.path.join(DATA_DIR, "teachers_list.json")
subjects_list_file = os.path.join(DATA_DIR, "subjects_list.json")
classes_list_file = os.path.join(DATA_DIR, "classes_list.json")
enrollments_list_file = os.path.join(DATA_DIR, "enrollments_list.json")

if __name__ == "__main__":
    main_menu(students_list_file, teachers_list_file, subjects_list_file, classes_list_file, enrollments_list_file)
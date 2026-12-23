import json
from abc import ABC, abstractmethod
from pathlib import Path

database = "school_data.json"               #to store the values in key-value pairs
data = {"students" : [], "teachers" : []}    #copy of the database

if Path(database).exists():                 #copying the database into data variable
    with open(database, "r") as f:
        content = f.read()
        if content:
            data = json.loads(content)

def save():                                 #initially we store and update values in data
    with open(database,"w") as f:           #so we've finally to store it original database
        json.dump(data,f,indent=4)            

class Person(ABC):                  #creating an abstract class and abstract methods that 
    @abstractmethod                 #every class that inherits this class must have to implement exact same methods in their class.
    def get_roles(self):            
        pass                        #it is like a blueprint that every other class that inherits this class 
                                    #must have to follow.
    @abstractmethod
    def register(self):
        pass

    @abstractmethod
    def show_details(self):
        pass

    @staticmethod                      #a checker to check whether the email is valid or not!
    def validate_email(email):
        if "@" in email and "." in email:
            return True
        else:
            return False    


class Students(Person):
    def get_roles(self):
        return "Student"
    try:
        def register(self):
            name = input("Enter your name :- ")
            age = int(input("Enter your age :- "))
            email = input("Enter your email :- ")
            roll_no = int(input("Enter your roll number :- "))

            if not Person.validate_email(email):
                print("Invalid email!")
                return

            for i in data["students"]:          #checking the roll no. is unique or not by iterating in each dictionary value of the key 'students' 
                if i["roll_no"] == roll_no:
                    print("Student roll number already exists!")
                    return

            data["students"].append({           #now we're appending a dictionary of value in 'students' key
                "name" : name,                 # i.e. every student has their own dictionary of values
                "age" : age,
                "email" : email,               # it means students is the key, and [{student1}, {student2}, {student}] are the list of dictionary values
                "roll_no" : roll_no,           # in which each dictionary contains unique {name, age, email, roll_no}
                "grades" : {}
            })        

            save()                              #now we dump the data into the original database
            print(f'Student "{name}" registered successfully!')
    except Exception as err:
        print(f"Sorry, Invalid input as {err}")

    def show_details(self):
        roll_no = int(input("Enter your roll number :- "))
        for s in data['students']:
            if s["roll_no"] == roll_no:
                grades = s['grades']
                avg = sum(grades.values())/len(grades) if grades else 0
                print(f"\nName : {s["name"]}")
                print(f"Roll number : {s["roll_no"]}")
                print(f"Grades : {grades}")
                print(f"Average : {avg}")
                return

    try:
        def add_grades(self):
            roll_no = int(input("Enter your roll number :- "))
            subject = input("Subject :- ")        
            marks = float(input("Enter your marks :- "))
            for i in data["students"]:
                if i["roll_no"] == roll_no:
                    i["grades"][subject] = marks
                    save()
                    print("Grades added successfully!")
                    return
            print("Error, Student not found!")    
    except Exception as err:
        print(f"Sorry, Invalid input as {err}")        


class Teachers(Person):
    def get_roles(self):
        return "Teacher"

    try:
        def register(self):
            name = input("Enter your name :- ")
            age = int(input("Enter your age :- "))
            email = input("Enter your email :- ")
            subject = input("Enter your subject :- ")
            emp_id = int(input("Enter your employeed ID number :- "))
        
            if not Person.validate_email(email):
                print("Invalid email!")
                return
        
            for i in data["teachers"]:          #checking the roll no. is unique or not by iterating in each dictionary value of the key 'students' 
                if i["emp_id"] == emp_id:
                    print("Teacher's employee ID already exists!")
                    return
        
            data["teachers"].append({           #now we're appending a dictionary of value in 'students' key
            "name" : name,                 # i.e. every student has their own dictionary of values
            "age" : age,
            "email" : email,               # it means students is the key, and [{student1}, {student2}, {student}] are the list of dictionary values
            "emp_id" : emp_id,           # in which each dictionary contains unique {name, age, email, roll_no}
            "subject" : subject,
            })        
        
            save()                              #now we dump the data into the original database
            print(f'Teacher "{name}" registered successfully!')
    except Exception as err:
        print(f"Sorry, Invalid input as {err}")

    def show_details(self):
        emp_id = int(input("Enter your employee ID number :- "))
        for t in data['teachers']:
            if t["emp_id"] == emp_id:
                print(f"\nName : {t["name"]}")
                print(f"Age : {t["age"]}")
                print(f"email : {t["email"]}")
                print(f"Subject : {t["subject"]}")
                print(f"Employee ID : {t["emp_id"]}")
                return
        print("Teacher not found!")

stud = Students()
teach = Teachers()

print("   SCHOOL MANAGEMENT SYSTEM\n")

print("Press 1 to register as a student")
print("Press 2 to register as a teacher")
print("Press 3 to add grades")
print("Press 4 to show a student's details")
print("Press 5 to show a teacher's details")

choice = int(input("\nPlease choose your option :- "))

if choice == 1:
    stud.register()
elif choice == 2:
    teach.register()
elif choice == 3 :
    stud.add_grades()
elif choice == 4:
    stud.show_details()
elif choice == 5:
    teach.show_details()

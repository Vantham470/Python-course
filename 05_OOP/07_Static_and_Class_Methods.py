# static methods = A method that belong to th class rather than any object from that class (instance)
#                  Usually used for general utility function 

# Instance methods = Best for operation on instances of the class (objects)
# Static methods   = Best for utility functions that do not need access to the class 

class Employee:
    
    def __init__(self, name, position):
        self.name = name
        self.position = position

    def get_info(self):
        return f"{self.name} = {self.position}"
    
    @staticmethod
    def is_valid_position(position):
        valid_positions = ["Manager", "Developer,", "Cyber security"]
        return position in valid_positions

employee1 = Employee("Levin", "Developer")
employee2 = Employee("Nita", "Manager")
employee3 = Employee("Randy", "Cybersecurity")


print(Employee.is_valid_position("Developer"))
print(employee1.get_info())
print(employee2.get_info())
print(employee3.get_info())

# Class methods = Allow operations related to the class  itself 
#                 Take (cls) as the first parameter, which represents the class itself.
# Instance methods = Best for operations on instance of the class (Object)
# Static methods   = Best for utility function that do not need to the class itself
# Class methods    = Best for class-level data or require access to the class itself
class Student:
    count = 0 
    total_gpa = 0

    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        Student.count += 1
        Student.total_gpa += gpa


    # INSTANCE METHOD
    def get_info(self):
        return f"{self.name} {self.gpa}"
    
    @classmethod
    def get_count(cls):
        return f"total # of student: {cls.count}"
    
    @classmethod
    def get_average_gpa(cls):
        if cls.count == 0:
            return 0
        else:
            return f"Average gpa: {cls.total_gpa / cls.count:.2f}"
    
student1 = Student("AxX", 9.0)
student2 = Student("Levin", 8.9)
student3 = Student("Randy", 10.0)

print(Student.get_count())
print(Student.get_average_gpa())


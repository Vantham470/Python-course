# class variables = shared among all instance of a class
#                   Defined outside the constructor 
#                   Allow you to share data all objects create form that class

class Student: 

    class_year = 2026
    num_students = 0

    def __init__(self, name, age ):
        self.name = name
        self.age = age
        Student.num_students += 1

student1 = Student("Levin", 19)
student2 = Student("Nita", 17)
student3 = Student("Vanntham", 19)
student4 = Student("Tra", 21)

# print(student1.name)
# print(student2.age)
# print(student2.name)
# print(student2.age)
# print(student2.class_year)
# print(Student.class_year)
# print(student1.name, student1.age)
print(f"My graduating class of {Student.class_year} has {Student.num_students} students")
print(student1.name)
print(student2.name)
print(student3.name)
print(student4.name)


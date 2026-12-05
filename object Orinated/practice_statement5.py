                         # Create a class named Student.

class Student:
    name = "AliAhmad"
    roll_number = 25
    
    def __init__(self, obt_marks,total_marks):
        self.__obt_marks = obt_marks
        self.__total_marks = total_marks
    def get_marks(self):
        return self.__obt_marks
    
    def total_marks(self):
        return self.__total_marks

    def get_percentage(self):
        return self.__obt_marks / self.__total_marks * 100
    
student1 = Student(450,500)

print("Name: ",student1.name)
print("Roll Number: ",student1.roll_number)
print("Total Marks: ",student1.total_marks())
print("Obtained Marks: ",student1.get_marks())
print("Perentage: ",student1.get_percentage())



    

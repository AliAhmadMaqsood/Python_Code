                                # Create a class named Employee
class Employee:
    def __init__(self):
        self.name = "Ahmad"
        self.id = 101
        self.__salary = 30000

    def get_salary(self):
        return self.__salary

    def annual_salary(self):
        return self.__salary * 12

employ = Employee()
print(employ.name)
print(employ.id)
print(employ.get_salary())
print(employ.annual_salary())

                        # OR          

# class Employee:
#     def __init__(self, name, id, salary):
#         self.name = name
#         self.id = id
#         self.__salary = salary

#     def get_salary(self):
#         return self.__salary

#     def annual_salary(self):
#         return self.__salary * 12

# employ = Employee("Ahmad", 101, 30000)
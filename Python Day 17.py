#Class
class Car:

#Method
    def show_details(self):
        print("Company :", self.company) 
        print("Color   :", self.color)
        print("Speed   :", self.speed)
#Objects
car1 = Car()

#Attributes
car1.company = "BMW"
car1.color = "Red"
car1.speed = 180

#Calling Method
print("Car 1 Details")
car1.show_details()

#Class
class Employee:
    company_name="ABC Corp"

    def __init__(self, name, age, position):
        self.name = name
        self.age = age
        self.position = position
 
emp1 = Employee("Victor",25,"Data analyst")
emp2 = Employee("Jones",30,"Git developer")

print(emp1.company_name, emp1.name, emp1.age, emp1.position)
print(emp2.company_name, emp2.name, emp2.age, emp2.position)


from abc import ABC, abstractmethod

class Employee(ABC):
    @abstractmethod
    def work(self):
        pass

class Developer(Employee):
    def work(self):
        print("type coding")
        
class Tester(Employee):
    def work(self):
        print("Test the process")
        
dev=Developer()
dev.work()

test=Tester()
test.work()
        

#Abstraction

class Car:
  def message(self):
    print("Message method called")


car1 = Car()
car1.message()

#Encapsulation

class Car:
    speed = 120

    def show_speed(self):
        print("Speed :", self.speed)

car1 = Car()
car1.show_speed()


#constructor and destructor

class car:
    def __init__(self):
        print("Cons called")

    def __del__(self):
        print("Dest called")

car1=car()
del car1
        
#inheritance

class Car:

    def move(self):
        print("Car is moving")

class BMW(Car):
    pass

car1 = BMW()
car1.move()


#Polymorphism

class Car:
    
    def sound(self):
        print("Car makes sound")

class Bike:

    def sound(self):
        print("Bike makes sound")

c = Car()
b = Bike()

c.sound()
b.sound()

#Constructor

class Car:

    def __init__(self):
        print("Constructor Called")

car1 = Car()


#Constructor with Attributes


class Car:

    def __init__(self, company, color):
        self.company = company
        self.color = color

    def show(self):
        print(self.company)
        print(self.color)

car1 = Car("Tesla", "Red")
car1.show()

#Destructor

class Car:

    def __del__(self):
        print("Destructor Called")

car1 = Car()

del car1


# create reservation

class RailwayReservation:

    def __init__(
        self,
        passenger_name,
        train_name,
        seat_number
    ):

        self.passenger_name = passenger_name
        self.train_name = train_name
        self.seat_number = seat_number

ticket1 = RailwayReservation(
    "Rahul Sharma",
    "Rajdhani Express",
    "A1-21")


print(ticket1.passenger_name)
print(ticket1.train_name)
print(ticket1.seat_number)

del ticket1


#access modifier

class Car:
    def __init__(self):
        self.brand = "BMW"        # public
        self._model = "X1"        # protected (convention)
        self._price = 5000000    # private

car1 = Car()

print(car1.brand)      
print(car1._model)  
print(car1._price)

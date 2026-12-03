class animal:
    def sound(self):
        print("Animal sound")

class birds(animal):
    def sound(self):
        print("Birds sound")

an = animal()
an.sound()

bird = birds()
bird.sound()



class animal:
    def eat(self):
        print("Animal can eat")

class dog(animal):
    def bark(self):
        print("Dog can bark")

class puppy(dog):
    def weep(self):
        print("Puppy can weep")

p = puppy()
p.eat()
p.bark()
p.weep()

class pro:
    def area(self,a):
        print(a*a)

    def surf(self,l,b):
        print(l*b)

p = pro()
p.area(5)
p.surf(5,3)


#using default arguments

class calculator:
    def add(self,a,b=0,c=0):
        return a+b+c

obj = calculator()

print(obj.add(10,20))
print(obj.add(10,20,30))
print(obj.add(10))


class student:
    def __init__(self,marks):
        self.marks = marks
    def __add__(self,other):
        return self.marks + other.marks

s1 = student(80)
s2 = student(90)

print(s1+s2)

# METHOD OVERRIDING

class animal:
    def sound(self):
        print("Animal make sounds")

class dog(animal):
    def sound(self):
        super.sound()
        print("sounds so cool")

obj = dog()
obj.sound()


class bankaccount:
    def __init__(self,balance):
        self.__balance = balance
    def deposit(self,amount):
        self.__balance += amount
    def get_balance(self):
     return self.__balance

account = bankaccount(5000)
account.deposit(1000)
print("balance:",account.get_balance())
    

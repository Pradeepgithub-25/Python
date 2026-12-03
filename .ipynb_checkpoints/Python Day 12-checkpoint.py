import math

s = math.sqrt(81)
print(s)


def message():
    print("Hello......")
print("Welcome")
message()


def mymessage(x):
    print("My name is:",x)

my=input("Enter your name:")
mymessage(my)

def add(x,y):
    return x+y

def mult(x,y):
    return x*y

print(add(5,6))
print(mult(5,6))


#with parameter and return type

def add(a,b):
    return a+b
print(add(2,3))

#without parameter and return type

def add(a,b):
    print(a+b)
add(2,3)

#without parameter and no return type

def add():
    a=2
    b=3
    print(a+b)
add()

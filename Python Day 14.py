'''ticket_price=2450
No_of_passangers=2
total_amount=ticket_price*No_of_passangers

print(total_amount)


def calculation(ticket_price,No_of_passangers):
    return ticket_price*No_of_passangers
result=3500*3
print(result)


import math
r=int(input("Enter the radius:",))
area=math.pi*r*r
print(area)

import math
def area(r):
    return math.pi*r*r
r=int(input("Enter the radius:",))
res=area(r)
print(res)'''

pant_price=50
quantity=10
final_price=pant_price*quantity

if final_price>5000:
    print("Discount:",final_price-(final_price*10/100))
elif final_price>2000:
    print("Discount:",final_price-(final_price*5/100))
else:
    print("Discount:",final_price-(final_price*1/100))


#arguments 


def greet(name):
    print("Hello,", name)
greet("Alice")


def reservation_status(passanger_name,ticket_status="confirmed"):
    print("Passanger name:",passanger_name)
    print("Ticket_status:",ticket_status)

reservation_status("Rahul Sharma")
reservation_status("Amit Verma", "Waiting")

#Use *args (Variable Length Arguments)

def passenger_booking(*passengers):
   print("Passenger List:")
   for name in passengers:
       print("Passenger :", name)

passenger_booking("Rahul Sharma","Priya Singh","Amit Verma","Neha Kapoor")

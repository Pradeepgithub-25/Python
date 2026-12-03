n=2
f=1

for i in range(1,n+1):
    f=f*i
print(f)

def fact(k):
    if k<=1:
        return 1
    else:
        return k*fact(k-1)

k=5
fact(k)

print(fact(k))



def func(r):
    return r*r

r=5
print(func(r))


#find square root using lambda function

sq=lambda x: x*x
print(sq(4))


sq=lambda x,y: x*x+y*y+2*(x*y)
print(sq(4,2))


#lambda with short hand if

oddeven=lambda x: "Even" if x%2==0 else "odd"
print(oddeven(7))


ticket_fares=[2500,3500,2000]

updated_fares=list(
    map(lambda fare:fare+100,
        ticket_fares))
print(updated_fares)


num=int(input("Enter the number:",))

if num%2==0:
    print("even")
else:
    print("odd")






def numbers(n):
    for i in range(1,n+1):
        print(i)

numbers(5)



def numbers(n):
    sum=0
    for i in range(1,n+1):
        sum=sum+i
    return sum

print(numbers(5))


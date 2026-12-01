#1
a=0
b=1

print("First 30 Fibonacci numbers:")

for i in range(30):
    print(a)
    next_number=a+b
    a=b
    b=next_number
#2
'''n= int(input("Enter the position(N):"))
a=0
b=1
if n<0:
    print("Invalid input")
for i in range(n):
    next_number=a+b
    a=b
    b=next_number
print("Fibonacci number at position",n,":",a)'''
#3
'''start=int(input("Enter starting position:"))
end=int(input("Enter ending position:"))
if start<0:
    print("Starting position cannot be negative")
elif end < start:
    print("Ending position must be greater than or equal to start")
else:
    a=0
    b=1
    print("Fibonacci numbers from position",start,"to",end,":")
    for i in range(end+1):
        if i >=start:
            print(a)
        next_number=a+b
        a=b
        b=next_number
'''

# Q1
age=int(input("Enter your age: "))
print("Your age is:", age)

# Q2
a=10
b=20
print("Before swapping: a =", a, "b =", b)
a,b=b,a
print("After swapping: a =", a, "b =", b)

# Q3
a=int(inptut("Enter number: "))
b=int(inptut("Enter number: "))
print(a+b)
print(a*b)
print(a/b)
print(a-b)
print(a%b)
print(a**b)

# Q4
n=int(input("Enter number: "))
if n%2==0:
    print("Even")   
else:
    print("Odd")

# Q5
a=int(input("Enter number: "))
b=int(input("Enter number: "))
c=int(input("Enter number: "))
if a>=b and a>=c:
    print("Largest number is:", a)
elif b>=a and b>=c:
    print("Largest number is:", b)
else:
    print("Largest number is:", c)


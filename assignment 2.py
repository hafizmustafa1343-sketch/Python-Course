# name: Muhammad Mustafa
# AWKUM(SRH Campus)


# Q:NO 1 Print numbers from 1 to 10 using a for loop.
for i in range(1, 11):
 print(i)

# Q:NO 2 Print even numbers from 2 to 20 using a for loop.
for i in range(2,21,2):
 print(i)

# Q:NO 3 Print all characters of the string "Python" using a loop.
char="Phyton"
for i in char:
 print(i)

# Q:NO 4 Print numbers from 5 to 1 using a loop.
for i in range(5,0,-1):
 print(i)

# Q:NO 5 Use a while loop to print numbers from 1 to 5.
i=1
while i<5:
 print(i)
 i+=1

# PART B

# Q:NO 1 Create a function that prints "Hello Python" when called
def name(): # Function declaration
 print("My name is Muhammad Mustafa")

name() # Function Calling

# Q:NO 2:
def print_number(num):
 print(num)
print_number(20)  # passing argument

# Q:NO 3 Create a function that takes two numbers and prints their sum.
def sum(num1, num2):
 add=num1+num2
 print(add)

sum(12,6)

# Q:NO 4 Create a function that takes one number and checks whether it is even or odd.
def number(num):
 if num%2==0:
    print(num,"is an EVEN Number")
 else:
    print(num,"is an ODD Number")

number(8)

# Q:NO 5 Create a function that prints numbers from 1 to 5 using a loop.
def numbers():
    for i in range(1, 6):
        print(i)

numbers()


# MINI PROJECT
def number_table(num):
    for i in range(1, 20):
        print(num, "x", i, "=", num * i)

number_table(7)
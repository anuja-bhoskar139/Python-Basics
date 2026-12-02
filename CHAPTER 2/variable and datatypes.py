 # ------- VARIABLE & DATATYPE ------- #

# variable is like a container which holds the data.
    # It is case sensitive - 1) It contains alphabets, digits and underscore only.
    #                        2) It's name can only start you an alphabet or underscore.
    #                        3) no white space is allowed while creating variable.

# Indentifier are the name of variable, functions, classes, modules in python.(for valid indentifiers the rules are given above)


# program practice -------->

# 1) write a python program to add two numbers 
a = 4
b = 5
print("sum :",a + b)

# 2)write a python program to find reminder when a number is divided by z
a = 37
print("Reminder when a is divided by b is",a % b)
b = 7

# 3)check the type of varible assigned using input() function
name = input("Enter your name :")
print(type(name))

# 4)use comparison operator to find out wheather a given varible a is greater then b or not.(34,80)
a = int(input("Enter first number :"))
b = int(input("Enter second number :"))
print("a is greater than b is",a>b)

# 5)write a python program to find an average of two numbers enterd by user
num1 = int(input("Enter first number :"))
num2 = int(input("Enter second number :"))
average = (num1 + num2) / 2
print("Average is",average)

# 6)write a python program to calculate the square of a number enterd by user
num = int(input("Enter a number :"))
print("Square is ",num ** 2)

# 7)create a varible name and store your name to it.print it
name = "Anuja"
print(name)

# 8)create varible age and city print(I am 18 years old and I live in nagpur)
age = 18
city = "Nagpur"
print("I am",age,"year old and I live in",city)

# 9)store two number in varible and print their sum
num1 = 3
num2 = 5
sum = num1 + num2
print(sum)

# ------- Datatype -------- #

# Datatype specifies the type of data or vaule a variable can hold.
# it is not neccessary to declar datatype in python as the python interpreter can directly detect the datatype called Dyanamic Typing.

# Datatype (types) - 1) Numeric (integer, float, complex number)
#                    2) Dictionary (mapping)
#                    3) Boolean (True or False)
#                    4) set  eg. s={1,2,5}
#                    5) sequence type (string, tuple, list, range)
#                    6) None type
#                    7) Binary type (bytes, bytearray, memoryview)


#program practice 

#for each varible identify the datatype using type()
int = 10
print(type(int))
float = 3.14
print(type(float))
a = "Hello"
print(type(a))
is_student = True
print(type(is_student))


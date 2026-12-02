# ------- IF-ELSE CONDTIONAL STATEMENT ------- #


# Example 
a = int(input("Enter your age: "))

if(a>=18):
    print("You are above the age of consent")
    print("Good for you")
else:
    print("You are below the age of consent")

print("End of program")


# 1) take user input and checks whether a number is positive or negative
num = int(input("Enter a number :"))
if num > 0 :
    print("Number is Positive")
else :
    print("Number is Negative")


# 2) take user input and check whether a person is eligible to vote or not
age = float(input("Enter your age :"))
if age >= 18 :
    print("congrates!!! \n You are Eligible to vote")
else :
    print("You are not Eligible to vote")


# 3) check whether a number is even or odd
num = 7 
if num % 2 == 0 :
    print("Even number")
else :
    print("Odd number")


# 4) check whether a student has passed or failed
marks = float(input("Enter a marks :"))
if marks >= 45 :
    print("Congrates!!! \n You are passed")
else :
    print("You are failed")


# 5) find whether two number are equal or not
num1 = 3
num2 = 8 
if num1 == num2 :
    print("Both are equal")
else :
    print("Both are not equal")



# write a program to find out whether a student has passed or failed if it requires a total of 40% and atleast 33 % in each subject to pass. Assume 3 subjects and take marks as an input from user
marks1 = int(input("Enter marks 1 :"))
marks2 = int(input("Enter marks 2 :"))
marks3 = int(input("Enter marks 3 :"))

total_percentage = (100 * (marks1 + marks2 + marks3))/300

if(total_percentage >= 40 and marks1>=33 and marks2>=33 and marks3>=33) :
    print("You are pass :", total_percentage)
else :
    print("You are failed :", total_percentage )
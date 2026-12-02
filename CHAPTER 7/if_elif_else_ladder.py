# ------- IF-ELSE CONDTIONAL STATEMENT ------- #

a = int(input("Enter your age: "))

if(a>=18):
    print("You are above the age of consent")
    print("Good for you")

elif(a<0):
    print("You are entering an invalid negative age")

elif(a==0):
    print("You are entering 0 which is not valid age")
    
else:
    print("You are below the age of consent")

print("End of program !!!")


# 1) find the greatest among three number
a = 3
b = 8 
c = 9
if a > b and a > c :
    print("a is greater")
elif b > a and b > c :
    print("b is greater")
else :
    print ("c is greater")


# 2) display grade according to the marks
marks = float(input("Enter your marks :"))
if marks >= 90 :
    print ("Grade A")
elif marks >= 75 :
    print("Grade B")
elif marks >= 50 :
    print("Grade C")
else : 
    print("Fail")


# 3) check whether a number is postive, negative or zero
num = 6
if num > 0 :
    print("Positive")
elif num < 0 :
    print("Negative")
else :
    print("Zero")



# 4) display the day according to the day number
day = 3 
if day == 1 :
    print("Monday")
elif day == 2 :
    print("Tuesday")
elif day == 3 :
    print("Wednesday")
elif day == 4 :
    print("Thursday")
elif day == 5 :
    print("Friday")
elif day == 6 :
    print("Saturday")
elif day == 7 :
    print("Sunday")
else : 
    print({"Inavlid day"})


# 5) create a simple calculator
a = int(input("Enter 1st number :"))
b = int(input("Enter 2nd number :"))
op = "+"

if op == "+" :
    print(a+b)
elif op == "-" :
    print(a-b)
elif op == "*" :
    print(a*b)
elif op == "/" :
    print(a/b)
else :
    print("Invalid operator")


# write a program to find greatest of four numbers entered by the user
a = int(input("Enter 1st number :"))
b = int(input("Enter 2nd number :"))
c = int(input("Enter 3rd number :"))
d = int(input("Enter 4th number :"))

if (a > b and a > c and a > d) :
    print("a is greater", a)
elif (b > a and b > c and b > d) :
    print("b is greater", b)
elif (c > a and c > b and c > d) :
    print("c is greater", c)
else :
    print("d is greater", d)



# 1) check whether a person is eligible for voting and has a voter ID
age = 20
voter_id = True

if age >= 18 :
    if voter_id == True :
        print("Allowed to vote")
    else :
        print("Voter ID required")
else :
        print("Not eligible to vote")


# 2) check login credentials
username ="anuja"
password ="1605"

if username == "anuja" :
     if password == "1605" :
          print("Login Successfully")
     else :
          print("Invalid password")
else :
     print("Invalid username")


# 3) check eligibility for admission
marks = 80
age = 19

if marks >= 60 :
     if age >= 18 :
          print("Eligible forn admission")
     else :
          print("Age requirement not satisfied")
else :
     print("marks requirement not satisfied")


# 4) check whether a number is positive and even
num = 12

if num > 0 :
     if num % 2 == 0 :
          print("Positive even number")
     else :
          print("Positive odd number")
else : 
     print("Number is not positive") 



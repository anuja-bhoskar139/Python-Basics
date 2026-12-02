# ------ DICTIONARY ------ #              (mutable)

# Dictionary are used to store data vaules in Key-Value Pair.

# Ther are unordered and don't allow duplicate keys
# Dictionary function : reffer from list
# Dictionary methods : d.keys(), d.value(), d.items(), d.get(), d.update(), d.pop(), d.popitem(), d.clear(), d.copy(), d.setdefault(), d.fromkeys()



dict = {}     #empty dictionary

info = {
    "key" : "value",
    "name" : "Sangeeta",
    "Learning" : "Coding",
    "Subjects": ["python","JavaScript","CSS","HTML"], # we can store list here also 
    "Today's_Topics" : ("dict","set"), # we can store and use tuples also 
    "age" : 20 ,            #it is very important to giving the comma otherwise it shows error 
    "is_adult":True,
    "cgpa" : 9.78
}
print(info)  


marks = {
    "Anuja": 100,
    "Komal": 98,
    "Janhavi" : 99,
}
print(marks, type(marks))
print(marks["Anuja"])


#DICTIONARY METHODS
print(marks.items())
print(marks.keys())
print(marks.update({"Isha": 56, "Anuja": 99}))
print(marks.get("Anuja"))
print(marks.values())

#imp concept
print(marks.get("Anuja"))
print(marks["Anuja"])
# both gives the same output but they are different
# print(marks.get("Anuja1")) # print none
# print(marks["Anuja1"])     # print key error set


# PRACTICE SET #

# 1) write a program to create a dictionary of hindi words with values as their english translation. Provides user with option to look it up !
words = {
    "madad": "help",
    "kursi": "chair",
    "billi": "cat",
}
word = input("Enter the word you want meaning of:")
print(words[word])

# 2 ) create an empty dictionary. Allow 4 friends to enter their favorite language as value and use key as their names. assume that the names are unique
d = {}
name = input("Enter friend name: ")
lang = input("Enter language name: ")
d.update({name : lang})

name = input("Enter friend name: ")
lang = input("Enter language name: ")
d.update({name : lang})

name = input("Enter friend name: ")
lang = input("Enter language name: ")
d.update({name : lang})

name = input("Enter friend name: ")
lang = input("Enter language name: ")
d.update({name : lang})

print(d)

# 3)if the name(key) of 2 friends are same, then what will happen to the program in problem no.2
# Ans : it update the dict, key ek hi rhegi jo updated rhegi

# 4)if the language(vaule) of 2 friends are same, then what will happen to the program in problem no.2
# ans : values same ho skti hai like python andn python


# 5) create a dictionary containing your name, age, and city and print it
dict = {
    "Name" : "Anuja",
    "Age" : 18,
    "City" : "Nagpur"
}
print(dict)

# 6) create a dictionary containing student details and print student's name and branch
student = {
    "Name" : "Anuja",
    "Section" : "A",
    "Branch" : "CSE"
}
print(student["Name"])
print(student["Branch"])

# 7) create a dictionary of 3 fruits and their prices and add one more fruit to it
fruits = {
    "mango" : 100,
    "apple" : 50,
    "pineapple" : 90
}
fruits.update({"grapes" : 90})
print(fruits)

# 8)create a dictionary of student marks.change the marks of one subject
marks = {
    "mathematics" : 99,
    "science" : 95,
    "english" : 90,
    "sanskrit" : 100,
}
marks.update({"english" : 92})
print(marks)

# 9) create a dictionary of 4 flowers and their colors and delete the one flower
flowers = {
    "rose" : "red",
    "jasmine" : "white",
    "sunflower" : "yellow",
    "hibiscus" : "pink",
}
flowers.popitem()
print(flowers)

# 10) create a dictionary of 5 prpgramming language and find its length
lang = {
    "1st programming language" : "python",
    "2nd programming language" : "java",
    "3rd programming language" : "c++",
    "4th programming language" : "html",
    "5th programming language" : "c",
}
print(len(lang))

# 11)create a dictionary of 3 students and their marks.print only the keys
marks = {
    "anuja" : 78,
    "komal" : 89,
    "kanha" : 100,
}
print(marks.keys())

# 12) check whether "pyhton" exists in a dictionary
lang = {
    "1st programming language" : "python",
    "2nd programming language" : "java",
    "3rd programming language" : "c++",
    "4th programming language" : "html",
    "5th programming language" : "c",
}
print(lang.get("python"))

# 13) create the dictionary containing 4 subjects and their marks, calculate the total marks
marks = {
    "mathematics" : 99,
    "science" : 95,
    "english" : 90,
    "sanskrit" : 100,
}
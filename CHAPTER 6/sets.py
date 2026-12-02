# --------- SETS ---------- #

#set is the collection of well deifine or multiple unique elements and it dosen't contain duplicate value.
# Sets are unordered collection of elements and it is mutable but it dosen't support indexing and slicing.
# Sets functions : len(), max(), min(), sum(), sorted(), set(), any(), all(), enumerate(), reversed(), filter(), map(), id()
# Sets methods : add(), update(), remove(), discard(), pop(), clear(), copy(), union(), intersection(), difference(), symmetric_difference(), intersection_update(), difference_update(), symmetric_difference_update(), isdisjoint(), issubset(), issuperset()


# most imp concept to know in sets which will also asked by the interviewer
# how to create empty set ??????
# remember!!!! that sets and dictionary both are enclosed with curly braces {}
sets = {}         # this is empty dictionary not set
empty = set()     # this is empty sets 

#note = dont use s = {} as it creates an empty dictionary


s = {1,3,2,5,6,5,8,5,9, "Anuja"}
print(s, type(s))    # sets can't print repeated elements and they print elements in unordered sequence
            # if you want ordered sequence you have to use list

#METHODS IN SETS

#consider the following set
s = {1,8,2,3,7}
s.add(466)
print(s)

print(len(s))

s.remove(466)
print(s)

s.pop()  #it remove random element fron the set
print(s)

print(s.clear())    #empty the set, it will print none

s1 = {1,56,7,34,1}
s2 = {4,6,9,8}
print(s1.union(s2))   #it take value of s1 as well as s2 with no repetition

s1 = {1,56,7,34,1}
s2 = {4,6,9,8,1,7}
print(s1.intersection(s2))  #it returns the overlapping vaules or repeated value

# PRACTICE SET #

# 1)Write a program to input eight numbers from the user and display all the unique numbers (once).
s = set()
n = input("Enter number :")
s.add(int(n))
n = input("Enter number :")
s.add(int(n))
n = input("Enter number :")
s.add(int(n))
n = input("Enter number :")
s.add(int(n))
n = input("Enter number :")
s.add(int(n))
n = input("Enter number :")
s.add(int(n))
n = input("Enter number :")
s.add(int(n))
n = input("Enter number :")
s.add(int(n))
print(s)

# 2) Can we have a set with 18(int) and "18"(str) as a value in it ?
s = set()
s.add(18)
s.add("18")
print(s)

# 3) What will the length of the folllowing set ?
s = set()
s.add(20)
s.add(20.0)
s.add("20")
print(len(s))  # most impt point to remember : 20 and 20.0 both are same 
               # if 20 == 20.0 it return true beacuse, it checks the value, datatype is dosen't matter 

# 4) s = {} what is the type of s?
s = {}
print(type(s)) # <class 'dict'> 

# 5) Can youn change the values inside a list which is containing in set S?   S = {8, 7, 12, "harry", [1,2] } 
# ans : there are two imp concept here, first we cant add list in set and second we cant change the set as it is immutable.

# 6)create the sets of five numbers and print it
s = {1,4,2,5,6}
print(s, type(s))

# 7)create a set from this list and print it, numbers = [1,2,3,4,5,6,7,8}
s = {1,2,3,4,5,6,7,8}
print(s)

# 8)create a set of four fruits and add one more fruit
fruits = {"mango", "apple","banana"}
fruits.add("grapes")
print(fruits)

# 9)create a set of 5 numbers and remove number 3 
num = {1,4,2,6,3,8}
num.remove(3)
print(num)

# 10)create a set of five colours and remove one colour using discard()
colours = {"pink", "blue", "red", "yellow","green"}
colours.discard("yellow")
print(colours)

# 11) create a set of 6 numbers and find its length
num = {3,5,67,64,2,4}
print(len(num))

# 12)find the union of two set
A = {1,2,3}
B = {3,4,5}
print(A.union(B))

# 13) find commom elements using two (intersection)
A = {1,2,3}
B = {3,4,5}
print(A.intersection(B))

# 14) find the element present in A but not in B (difference)





# 15) check whether 5 exits in a set

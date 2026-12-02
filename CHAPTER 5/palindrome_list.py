# WAP to check if a list contains a Palindrome of elements.(Hint:use copy() method)

list1 = [1,2,1]
list2 = [1,2,3]
copy_list1 = list1.copy()
copy_list1.reverse()
print(list1)
copy_list2 = list2.copy()
copy_list2.reverse()
print(list2)

#Check the list is palindrome or not
if(copy_list1 == list1):
    print("list 1 is Palindrome")
    if(copy_list2 == list2):
        print("List2 is palindromic ")
    else:
        print("list2 is not palindromic")    
else:
    print("list 1 is NOT Palindrome")
list3 = ["m","a","a","m"]
copy_list3 = list3.copy()
copy_list3.reverse()
print(list3)
if(copy_list3 == list3):
    print("list 3 is Palindrome")
else:
    print("list 3 is NOT Palindrome")
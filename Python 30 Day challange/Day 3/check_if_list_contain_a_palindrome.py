list1=[1,2,1]
list2=[1,2,3]
list1_copy=list1.copy()
list1_copy.reverse()
if list1_copy == list1:
    print("list1 contain a palindrome")
else:
    print("list1 does not contain a palindrome") 
list2_copy=list2.copy()
list2_copy.reverse()
if list2_copy == list2:
    print("list2 contain a palindrome")
else:
    print("list2 does not contain a palindrome")       
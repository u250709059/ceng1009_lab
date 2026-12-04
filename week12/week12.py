# def combinelist(list1,list2):
#     combined = list1 + list2
#     print(combined)
#
# list1=[1,2,3,4]
# list2=["red","yellow","green","blue"]
# combinelist(list1,list2)

# def print_common_elements(lista,listb):
#     for i in lista:
#         if i in listb:
#             print(i)
# a=[1,2,3,4,5]
# b=[3,4,5,6,7]
# print_common_elements(a,b)


# def palindrome(alist):
#     if alist[::-1]==alist:
#         print("palindrome")
#     else:
#         print("not palindrome")
# list=[1,2,3,2,1]
# list2=[4,5,6,]
# palindrome(list)
# palindrome(list2)

# def second_largest(lst):
#     largest=max(lst)
#     second=None
#     for elem in lst:
#         if elem != largest:
#             if second == None or elem > second:
#                 second=elem
#     return second
# a=[10,3,8,10,2]
# print(second_largest(a))

# def filter_range(alist):
#     new_list=[]
#     for i in alist:
#         if i>= 10 and i<=50:
#             new_list.append(i)
#     print(new_list)
# a=[10,25,50,51,33,8]
# filter_range(a)
# def interLeaveString(string1,string2):
#     result = ""
#     for i in range(len(string1)):
#         result += string1[i]+string2[i]
#     return result
# print(interLeaveString("CAT","DOG"))
# def factorial(n):
#     result=1
#     for i in range(1,n+1):
#         result *= i
#     return result
# def isstrong(n):
#     total=0
#     for digit in str(n):
#         total=total+factorial(int(digit))
#     return total==n
# print(isstrong(145))

# passed=0
# failed=0
# total=0
# count=0
# score=int(input("enter score:"))
# while score !=-1:
#     if score>=60:
#         passed=passed+1
#     else:
#         failed=failed+1
#     total=total+score
#     count= count+1
#     score=int(input("enter score:"))
#     print("Passed:",passed)
#     print("Failed:",failed)
#     if count==0:
#         print("No scores entered")
#     else:
#         print("Average:",total/count)

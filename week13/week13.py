# def letterTaple(text):
#     alphabet="abcdefghijklmnopqrstuvwxyz"
#     count={}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch]+=1
#             else:
#                 count[ch]=1
#     for letter in sorted(count):
#         print(letter,count[letter])
# sentence=input("enter a sentence:")
# letterTaple(sentence)
# def letterTaple(text):
#     text=text.lower()
#     for letter in "abcdefghijklmnopqrstuvwxyz":
#         n=text.count(letter)
#         if n>0:
#             print(letter,n)
# letterTaple("this is string ")

# def add_fruit(inventory,fruit,quantity=0):
#     if fruit in inventory:
#         inventory[fruit]+=quantity
#     else:
#         inventory[fruit]=quantity
# new_inventory={}
# add_fruit(new_inventory,"strawberries" , 10)
# print("strawberries" in new_inventory)
# print(new_inventory)
# add_fruit(new_inventory,"strawberries" , 25)
# print(new_inventory)
#
# add_fruit(new_inventory,"bananas")
# print(new_inventory)
# for key,value in new_inventory.items():
#     print(key,value)
# def translator(sentence):
#     pirate={"sir":"matey","hotel":"fleabag inn","student":"swabbie","boy":"matey",
#             "madam":"proud beauty","professor":"foul blaggart","hello":"avast",
#             "students":"swabbies"}
#     result=[]
#     for word in sentence.split():
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#     return" ".join(result)
# print(translator("hello there students"))

# grades={"Ayşe":[85,92,78],"Mehmet":[55,61,48],
#         "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}
# def average(scores):
#     total=0
#     for score in scores:
#         total+= score
#     return total/len(scores)
#
# def getGrate(mark):
#     if mark >=90:
#         return "A"
#     elif mark >=80:
#         return "B"
#     elif mark >=70:
#         return "C"
#     elif mark >=60:
#         return "D"
#     else:
#         return "F"
#
# def reportGrades(grades):
#     for name in grades:
#         avg=average(grades[name])
#         print(name,round(avg,1),getGrate(avg))
#
# def topStudents(scores):
#     best=None
#     for name in scores:
#         if best is None or scores[name]>scores[best]:
#             best=name
#     return best
# reportGrades(grades)
# print("en yüksek not:",topStudents(grades))




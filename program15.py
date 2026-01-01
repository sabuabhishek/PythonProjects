list1=[]
a=int(input("Enter the no of elements in list 1:"))  
for i in range(0,a):
      integer1=int(input("Enter integers:"))
      list1.append(integer1)
list2=[]
b=int(input("Enter the no of elements in list 2:"))  
for i in range(0,b):
      integer2=int(input("Enter integers:"))
      list2.append(integer2)
if len(list1)==len(list2):
      print("Lists are of same length")
else:
      print("Lists are of different length")
if sum(list1)==sum(list2):
      print("Sum of lists are equal")
else:
      print("Sum of lists are not equal")
common=[]
for each in list1:
      if each in list2:
           common.append(each)
if(common):
      print("Common elements in both lists are:",common)
else:
      print("No common elements in both lists")
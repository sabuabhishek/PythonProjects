list1=[] 
a=int(input("Enter the no of elements in list 1:"))  
for i in range(0,a): 
      color1=input("Enter colors:") 
      list1.append(color1) 
list2=[]
b=int(input("Enter the no of elements in list 2:"))  
for i in range(0,b):
      color2=input("Enter colors:") 
      list2.append(color2) 
set1=set(list1) 
set2=set(list2) 
print("First list is:",list1)
print("Second list is:",list2) 
print("Colour difference:",set1-set2)     
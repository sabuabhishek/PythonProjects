str=input("Enter a string:") 
if(str[-3:]=='ing'): 
      str=str+'ly' 
else: 
      str=str+'ing' 
print("Newstring is",str) 
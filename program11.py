list=[] 
n=int(input("Enter the Limit:")) 
for i in range(0,n): 
      fname=input("Enter the  name:") 
      list.append(fname) 
print("List of names:",list) 
count=0 
for name in list: 
      count=count+name.count('a') 
print("Total occurence of a is:",count) 
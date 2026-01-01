list=[] 
n=int(input("Enter the no of elements:")) 
print("Enter numbers:") 
for i in range(0,n): 
        num=int(input()) 
        list.append(num) 
print("Original List:",list)
updatedlist=[]
for i in range(0,n): 
        if((list[i]%2)!=0): 
          updatedlist.append(list[i]) 
print("Updated List is:",updatedlist)
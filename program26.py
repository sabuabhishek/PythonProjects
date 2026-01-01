N=int(input("Enter the number of steps:"))
for i in range(1,N+1): 
      print('\n') 
      for j in range(1,i+1): 
            num=j*i
            print(num,'\t',end="")
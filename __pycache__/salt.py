num=int(input("enter :"))
for row in range(num):#[0,1,2,34,] #0
    for col in range(num):
        if row==0 or row==num-1 or col==0 or col==num-1:
            print("#",end=" ")
        else:
            print(" ",end=" ") 
    print()           
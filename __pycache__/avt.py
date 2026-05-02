# num=int(input("enter :"))

# for row in range(num):
#     for col in range(num-row):
#         print("1",end=" ")
#     print()    

num=int(input("enter :"))
mid=num//2 
left,right=mid,mid


for row in range(num):
    for col in range(num):
        if col>=left and col<=right:
            print("#",end=" ")   
        else:
            print(" ",end=" ")
    if row>=mid:
        left+=1
        right-=1
    else:
        left-=1
        right+=1    
    print()                 
    
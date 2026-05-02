#take the input 1 from the users
num1=int(input("enter your numbers"))
#take the input 2 from the users
num2=int(input("enter your numbers"))
#take the input 3 from the users
num3=int(input("enter your numbers"))
#check the condition if num1 is greater
if num1>=num2 and num1>=num3:
    largest=num1
#check the condition if num2 is greater
elif num2>=num1 and num2>=num3:
    largest=num2
else:
#check the condition if num3 is greater
    largest=num3
print("the largest number:",largest)
        
     
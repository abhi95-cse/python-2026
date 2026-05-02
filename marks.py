#get marks from student
mark=int(input("enter your marks :"))
#check marks is greater then 35
if mark>=35:
    #print pass
    print("pass")
    # check marks greater than 90
    if mark>=90:
        #print medical
        print("medical")
    # check marks is greater than 75
    elif mark>=75:
        #print engineering
        print("engineering")
    #marks less than 75
    else:
        #print degree college
        print("degree")
    #marks less than 35
else:
    #print failed
    print("fail")
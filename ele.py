units=int(input("enter the number of units conusemd"))
bill=0
if units<=200:
    bill=0
    print("free")
elif units<=300:
    bill=(units-200)*1.5
elif units<=400:
    bill=(100*1.5)+(units-300) * 3
elif units<=500:
    bill=(100*1.5)+(100*3)+(units-400) *5
else:
    bill=(100*1.5)+(100*5)+(100*3)+(units-500)*7
print("electrity bill",bill)
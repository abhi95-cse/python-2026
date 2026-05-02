class student:
    def __init__(self,name,regno,m1,m2,m3):
        self.name=name
        self.regno=regno
        self.m1=m1
        self.m2=m2
        self.m3=m3

        def avg(self):
            print((self.m1+self.m2+m3)/3)

count=int(input("how many students:"))
st__lst=[]
for i in range(count):
    name=input("students name:")
    regno=int(input("regno:"))
    m1=int(input("mark1 :"))            
    m2=int(input("mark2 :"))            
    m3=int(input("mark3 :"))
    st=student(name,regno,m1,m2,m3)
    st__lst.append(st)

for stud in st__lst:
    print(f"{stud.name} : {stud.avg()}")      
            



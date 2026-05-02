class student:
    def __init__(self,name,regno,marks):
        self.name=name
        self.regno=regno
        self.marks=marks
    def display(self):
        print(F"name:{self.name},regno:{self.regno},marks:{self.marks}")

name=input("enter the name: ")
regno=input("enter the regno: ")   
marks=int(input("enter marks: "))

stu=student(name,regno, marks)
stu.display()
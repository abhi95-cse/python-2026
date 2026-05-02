file=open("demo.txt",'r')
print(file.tell())  #0
contents=file.read(6)
print(file.tell()) #6
file.seek(0)
print(file.tell()) #0

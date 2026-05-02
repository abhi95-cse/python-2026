words=[]
with open("demo.txt",'r') as f:
    for line in f.readlines():
        for word in line.split():
            words.append(word)
print(words)


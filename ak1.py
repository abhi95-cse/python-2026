a={1,2}
b={3,4,5,}
a=a.union(b)
print(a)
b.add(6)
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_different)
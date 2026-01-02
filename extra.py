A= [1, 2, 2, 3, 4, 4]
op = set(A)
print(op)



s = {10, 20, 30}
op = tuple(s)
print(op)



s = {1, 2}
lst = [2, 3, 4]

s.update(lst)
print(s)



a = {1, 2, 3, 4}
b = {3, 4, 5}

c = a - b
print(c)



data = [5, 6, 5, 7, 6, 8]
unique_values = set(data)
print(unique_values)



s = {"apple", "banana", "cherry"}

print("apple" in s)
print("grape" in s)


s1 = {1, 2}
s2 = {3, 4}

s3= s1.union(s2)
print("union of:",s3)


text = "programming"
op = set(text)
print(op)


s = {10, 20, 30}

s.discard(20)
s.discard(60)  
print(s)


a = {1, 2, 3}
b = {2}

c= a.difference(b)
print(c)

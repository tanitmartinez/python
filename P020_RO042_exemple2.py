#P020_RO042_exemple2.py

a = int(input("a = "))
b = int(input("b = "))
c = int(input("c = "))

if a < b or c <= b:
    t = a + b
    
else:
    t = b - c
    
print("a= ", a, "t=", t)
print("b= ", b, "t=", t)
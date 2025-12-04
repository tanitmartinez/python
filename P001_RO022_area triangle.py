#P001_RO022_area triangle.py

from math import *
#a = 4
a = int(input("valor d'a =" ))
#b = 7
b = int(input("valor de b ="))
#c = 6
c = int(input("valor de c ="))

semiperimetre = (a + b + c)/2
t = semiperimetre
s = round (sqrt(t*(t-a)*(t-b)*(t-c)),3)

print("t = ", t, "cm")
print("s = ", s, "cm2")
#print(cos(s))
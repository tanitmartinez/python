#P027_RO071_exercici5.py

#apartat a
p = 300
x = 0.04/12
n = 12 * 15
a = p * (((1+x)**n)-1)/x
print("valor acumulat =", a)

#apartat b
x = 0.04/12
n = 12*20
a = 200000
p = a / ((((1+x)**n)-1)/x)
print("valor de cada dipòsit mensual p =", p)


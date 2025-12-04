#P006_RO027_descompte.py

n = float(input("numero de llàntia = "))
p = float(input("preu de cada llàntia = "))

if n > 4:
    p = p * 0.9

t = n * p

print ("preu a pagar =" , t)

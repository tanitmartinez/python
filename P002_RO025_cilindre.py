#P002_RO025_cilindre.py

pi = 3.1415

radi = 25
altura = 36

print ("Àrea i volum d’un cilindre. Dades en cm")
#volum = pi * radi * radi * altura
#volum = pi* radi **2 * altura
volum = pi * pow (radi, 2) * altura

print ("Volum = ", volum, "cm3")

radi = int (input ("radi= ")) 
altura = int (input ("altura = "))


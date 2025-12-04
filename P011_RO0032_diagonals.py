#P011_RO0032_diagonals.py

from math import *

base = int(input("base del bloc = "))
altura = int(input("alçada del bloc = "))
amplada =  int(input("amplada del bloc= "))

diagonal_perfil = sqrt(base**2 + altura**2)
diagonal_planta = sqrt(base**2 + amplada**2)
diagonal_alcat = sqrt(amplada**2 + altura**2)

print ("diagonal perfil =", diagonal_perfil)
print ("diagonal planta =", diagonal_planta)
print ("diagonal alçat =", diagonal_alcat)
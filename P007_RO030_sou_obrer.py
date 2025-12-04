#P007_RO030_sou_obrer.py

hores = float(input("hores = ")) #c
preu_hora = float(input("preu per hora = ")) #t
reduccions = float(input("reduccions = ")) #d

if hores == 40:
    sou_setmana = (hores * preu_hora) - reduccions
    
else:
    sou_setmana = (preu_hora * 40) + 1.5 * preu_hora * (hores - 40) - reduccions
    
print ("sou setmana =" , sou_setmana)
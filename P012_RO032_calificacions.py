#P012_RO032_calificacions.py


from math import*
nota1 = float(input("nota 1 ="))
nota2 = float(input("nota 2 ="))
nota3 = float(input("nota 3 ="))

if nota2 < nota1 > nota3:
    print("la nota més alta és nota 1 amb valor:", nota1)
    
if nota1 < nota2 > nota3:
    print("la nota més alta és nota 2 amb valor:", nota2)
    
if nota1 < nota3 > nota2:
    print("la nota més alta és nota 3 amb valor:", nota3)

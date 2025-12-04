#P004_RO025_Parimtetica_04.py

print ("menú progressió aritmètica	")
print ("-------------------------------- \n")
print ("prem l'opció de càlcul:		\n")
print ("opció 1: derrer terme an")
print ("opció 2: primer terme a1")
print ("opció 3: número de termes n")
print ("opció 4: diferència o raó d")
opcio = int(input("prem l'opció entre 1 i 4 "))

if opcio == 1: # == comprobació 1 sí o 2 no
    a1 = eval(input("a1 = ")) #eval: fracció
    n = int(input("n = "))
    d = eval(input("d = "))

    interacions = n
    n = 1
    while n <= interacions:
        an = a1 + (n - 1) *d
        print (round (an,2),end = " ")
        n = n + 1
              

if opcio == 2:
    an = eval(input("an = "))
    n = int(input("n = "))
    d = eval(input("d = "))

    interacions = n
    n = 1
    while n <= interacions:
        a1 = an - (n - 1) *d
        print (round (a1,2),end = " ")
        n = n + 1

if opcio == 3:
    an = eval(input("an = "))
    a1 = int(input("a1 = "))
    d = eval(input("d = "))

    n = ((an - a1) / d) + 1
    
    if n == int(n):
        print("n = ",int(n))
    else:
        print ("el numero de termes ha de ser un sencer")

if opcio == 4:
    pass
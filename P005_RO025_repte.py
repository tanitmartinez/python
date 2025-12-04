#P005_RO025_repte.py

examens = int(input("nota d'examens sobre 100 = ")) #70%
leccions = int(input("nota de leccions sobre 10= ")) #20%
tasca1 = int(input("nota de tasca 1 sobre 10 = "))#10%
tasca2 = int(input("nota de tasca 2 sobre 10 = "))
tasca3 = int(input("nota de tasca 3 sobre 10 = "))

examens = examens * 0.7 
leccions = leccions * 0.2 * 10
tasques = (tasca1 + tasca2+ tasca3) / 3 * 0.1 * 10
nota = examens + leccions + tasques

print ("nota final =" , nota)
#A1_truita_patates.py

numPersones = 4
numOus = 0
numPatates = 0
numCebes = 0

amb_sal = True
amb_ceba = True

numPatates = numPersones + 1
numOus = numPersones + 2

print("per fer una truita per", numPersones, "necessitem")
print("  ", numOus, "ous")
print("  ", numPatates, "patates")

if amb_ceba == True:
    numCebes = 1
    
if amb_sal == True:
    print(" sal")

print("comencem a cuinar")

for i in range (1, numPatates):
    print(" pela i talla patata", i)
    
print("en una paella, aboca suficient oli per cobrir les patates")
print("quan l'oli estigui calent, afageix les patates")

print("mentre cuinem les patates, trenca i bat els ous")
for i in range (1, numOus):
    print(" trenca i posa l'ou al bol", i)
    
if amb_sal:
    print("afageix la sal als ous")

print("batre els ous")
print("quan estiguin llestes, treu les patates de la paella i escorre l'oli")

if amb_ceba:
    print("talla, la ceba, fregeix-la i quan estigui daurada afageix-la a barreja")

print("aboca la barreja a la paella")
print( "-cuina durant 5 minuts")
print( "-amb compte, girar-la")
print( "-cuina durant 5 minuts més")

print("la teva truita està llesta per menjar!")
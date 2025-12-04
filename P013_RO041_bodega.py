#P013_RO041_bodega.py

n = int(input("numero de paquets: "))
pes_maxim = 0
i = 1
while i <= n:
    print("pes del paquet ", i, " en kg", end = " ")
    pes = int(input(" "))
    if pes > pes_maxim:
        pes_maxim = pes
    i = i + 1
print("Pes màxim: ", pes_maxim, " kg")

#mateix repte resolt amb for
pes_maxim = 0
for i in range (1, n+1,1): #el,1 és perque vagi d'un en un
    print("pes del paquet ", i, " en kg", end = " ")
    pes = int(input(" "))
    if pes > pes_maxim:
        pes_maxim = pes
    #i = i + 1
print("Pes màxim: ", pes_maxim, " kg")
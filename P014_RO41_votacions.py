#P014_RO41_votacions.py

n = int(input("numero de votacions: "))
vot_si = 0
vot_no = 0
vot_nul = 0

i = 1
while i < n + 1:
    print("vot", i, " =", end = " ")
    vot = int(input(" "))
    if vot == 1:
        vot_si = vot_si + 1
    elif vot == 0:
        vot_no = vot_no + 1
    else:
        print(
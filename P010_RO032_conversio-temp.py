#P009_RO032_conversio-temp.py

t = float(input( "temperatura ="))
print("conversió a ºC = 1")
print("conversió a ºC = 2")
conversio = int(input("prem 1 o 2 segons la conversió que vulguis fer"))

if conversio == 1:
    t = 5/9 * (t - 32)
    print ("temperatura en ºC=" , t)

if conversio == 2:
    t = 32 + 9 * t/5
    print ("temperatura en F=" , t)


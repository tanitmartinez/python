#exercici_4

# c= cost mensual per cada x articles
# v= ingrés per la venda de x articles
x=int(input("numero d'artícles: "))

c = 50 + 2*x
v = 2.4*x

print("cost:", c, "ingrés:", v)

ganancia = v - c

print("haurà guanyat", ganancia, "€")

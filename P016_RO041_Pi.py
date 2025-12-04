#P016_RO041_Pi.py


n = int(input("nombre de termes"))

k = 1
pi_4 = 0

for i in range (1, n+1):
    terme_n = i
    if terme_n % 2 != 0: #% = resultat de la divisió i ! = diferennt de
       pi_4 = pi_4 + (1/k)
    if terme_n % 2 == 0:
        pi_4 = pi_4 + (1/k) *(-1)
    k = k + 2
    pi = 4 * pi_4
    i = i + 1
        
print("pi = ", pi)
   

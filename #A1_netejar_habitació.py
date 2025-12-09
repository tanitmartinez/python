#A1_netejar_habitació

dies_sense_netajar = int(input("L'habitació no s'ha netejat en:"))


roba_neta = 3
roba_bruta = 4
roba_al_armari = roba_neta + roba_bruta
llit_per_fer = True
escombrar = True
treure_la_pols = True



while dies_sense_netajar > 6:
    print ("He de netejar l'habitació!")
    print ("Al armari hi ha " , roba_al_armari, "peçes de roba que he utilitzat aquest setmana. Plegaré i guardaré el que encara estigui net i posaré a rentar el que no.")
    
        #organitzar roba
    for i in range (1, roba_al_armari):
        if roba_neta > 0:
            print("Aquesta peça està neta, per tant la puc doblegar i guardar-la.")
            roba_neta  = roba_neta - 1
            
        else:
            print ("Aquesta peça està bruta, per tant va al cistell per rentar-la.")
            roba_bruta = roba_bruta - 1

    print("Ara l'armari està endreçat! Només em queda fer les últimes tasques.")

        #fer tasques finals.
    if llit_per_fer:
        print("Primer faré el llit, només he d'estirar els llençols, doblegar la manta i posar els coixins")
        
        tasques_llit = 3
        for i in range (1, tasques_llit + 1):
            print("Faig el pas número", i)
        llit_per_fer == False
    
    if escombrar:
        print("Ara escombraré, és una tasca fàcil")
        print("He acabat en 5 min!")
        escombrar == False
    
    if treure_la_pols:
        print("Finalment, treuré la pols. També és una tasca fàcil, però més entretinguda")
        print("Per fi, he acabat després de 15 min.")
        treure_la_pols == False
        
    dies_sense_netajar = 0


print("La meva habitació està neta! Ja he acabat de netajar i puc anar a dormir :)")
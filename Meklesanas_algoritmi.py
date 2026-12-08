#01.12.2026
#Lineārā meklēšana sarakstā 


def liniear_search(saraksts, x):
    salidzinajums = 0

#Pārbauda katru elementu pec kartas

    for i in range(len(saraksts)):
        salidzinajums += 1
        if saraksts[i] == x:
            print("salidzinajuma skaits:", salidzinajums)
            return i    
    print("salidzinajuma skaits:", salidzinajums)
    return -1
 #nav atrasts

saraksts = ["Anna", "Jānis", "Laura", "Mārtiņš"]   #videjais skolens
rezultats = liniear_search(saraksts, "Laura")
if rezultats != -1:
    print(f"Atrasts skolens! Indekss: {rezultats}")
else:
    print("nav saraksta")



rezultats = liniear_search(saraksts, "Anna")    #sakuma skolens
if rezultats != -1:
    print(f"Atrasts skolens! Indekss: {rezultats}")
else:
    print("nav saraksta")


rezultats = liniear_search(saraksts, "Mārtiņš")    #beigas skolens
if rezultats != -1:
    print(f"Atrasts skolens! Indekss: {rezultats}")
else:
    print("nav saraksta")



rezultats = liniear_search(saraksts, "Viktorija")    #parbaude skolena kura nav
if rezultats != -1:
    print(f"Atrasts skolens! Indekss: {rezultats}")
else:
    print("nav saraksta")
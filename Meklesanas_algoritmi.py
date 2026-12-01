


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

saraksts = ["Anna", "Jānis", "Laura", "Mārtiņš"]
rezultats = liniear_search(saraksts, "Laura")
if rezultats != -1:
    print(f"Atrasts skolens! Indekss: {rezultats}")
else:
    print("nav saraksta")
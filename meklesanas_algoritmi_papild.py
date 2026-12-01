def liniear_search(saraksts, x):
    atrastie_indeksi = []
    salidzinajums = 0

#Pārbauda katru elementu pec kartas

    for i in range(len(saraksts)):
        salidzinajums += 1
        if saraksts[i] == x:
            atrastie_indeksi.append(i)
    print("salidzinajuma skaits:", salidzinajums)
    return atrastie_indeksi


saraksts = ["Anna", "Jānis", "Anna", "Laura", "Anna"]

rezultats = liniear_search(saraksts, "Anna")  #
if len(rezultats)  > 0:
    print(f"Atrasts skolens! Indekss: {rezultats}")
else:
    print("nav saraksta")

print("-------------------------------------------------------------------------------------------------------------------------")

rezultats = liniear_search(saraksts, "Jānis")
if len(rezultats)  > 0:
    print(f"Atrasts skolens! Indekss: {rezultats}")
else:
    print("nav saraksta")

print("-------------------------------------------------------------------------------------------------------------------------")

rezultats = liniear_search(saraksts, "Viktorija")
if len(rezultats)  > 0:
    print(f"Atrasts skolens! Indekss: {rezultats}")
else:
    print("nav saraksta")

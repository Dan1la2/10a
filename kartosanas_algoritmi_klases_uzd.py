#Tu strādā skolas sporta dienas organizēšanas komandā. Pēc skrējiena rezultātiem ir iegūti skolēnu finiša laiki (sekundēs), taču tie ir pierakstīti nejaušā secībā: points = [78, 45, 92, 60, 85].

#Pirms rezultātu publicēšanas ir nepieciešams tos sakārtot tā, lai

#pirmais sarakstā būtu ātrākais rezultāts;
#pārējie rezultāti sekotu aiz pirmā augošā secībā.
#Tavs uzdevums ir izveidot Python programmu, kas sakārto finiša laikus, izmantojot Bubble Sort algoritmu.

#Programmai jāspēj

#·         secīgi salīdzināt blakus esošos laikus;

#·         apmainīt blakus esošos laikus vietām, ja tie nav sakārtoti pareizā secībā;

#·         atkārtot iepriekšminēto procesu, līdz visi rezultāti ir sakārtoti vajadzīgajā secībā;

#·         noteikt, cik salīdzinājumu tika veikts;

#·         noteikt, cik apmaiņas darbību tika veikts;

#·         pārtraukt algoritmu, ja dati jau ir sakārtoti.

 

#Programmai jāveic šādas darbības.

#1.       Jāizveido funkcija def bubble_sort(saraksts).

#2.       Jānosaka saraksta garums, izmantojot len(saraksts).

#3.       Jāizveido divi cikli: ārējais cikls atkārto pārbaudi, iekšējais cikls salīdzina blakus esošos elementus.

#4.       Ja no diviem elementiem elements pa kreisi ir lielāks nekā elements pa labi, tie jāapmaina vietām (nedrīkst izmantot sort() vai sorted()).

#5.       Jāievieš optimizācija – ja vienā pilnā ciklā nenotiek neviena apmaiņa, algoritms jāpārtrauc.

#6.       Jāsaskaita un jāizvada veikto salīdzinājumu skaits.

#7.       Jāsaskaita un jāizvada veikto apmaiņu skaits.

#8.       Jāizvada sakārtotais saraksts.

 
#Programma jāpārbauda ar šādiem piemēriem.

#[]

#[1]

#[5, 5, 5]

#[1, 2, 3, 4]

#[9, 7, 5, 3, 1]


points = [1045, 1002, 1098, 1011, 1005]
#1.       Jāizveido funkcija def bubble_sort(saraksts).
def bubble_sort(saraksts):
    #Jānosaka saraksta garums, izmantojot len(saraksts)
    sarakstaGarums = len(saraksts) #Elementu skaits
    salidzinajumi = 1
    apmainas = 0

#Jāievieš optimizācija – ja vienā pilnā ciklā nenotiek neviena apmaiņa, algoritms jāpārtrauc.


    #Jāizveido divi cikli: ārējais cikls atkārto pārbaudi, iekšējais cikls salīdzina blakus esošos elementus.
    for sarakstaElements in range(sarakstaGarums):

        notikaApmaina = False

#Jāsaskaita un jāizvada veikto salīdzinājumu skaits.

        salidzinajumi+=1

        
        #iekšējais cikls salīdzina blakus esošos elementus
        for salidzinajamaisElements in range(sarakstaGarums - sarakstaElements -1):
            if saraksts [salidzinajamaisElements] > saraksts[salidzinajamaisElements+1]: #salidzinajamaisElements+1 - blakus
                saraksts[salidzinajamaisElements],saraksts[salidzinajamaisElements+1] = saraksts[salidzinajamaisElements+1], saraksts[salidzinajamaisElements]
                apmainas += 1
                notikaApmaina = True
        if not notikaApmaina:
            break

    print("Sakartošanas rezultats: ", saraksts)
    print("Salīdzinajumu skaits: ", salidzinajumi)
    print("Apmaiņu sakits: ", apmainas)


points = [1045, 1002, 1098, 1011, 1005]
bubble_sort(points)



parbaudes = [
    [],
    [1],
    [5, 5, 5],
    [1, 2, 3, 4,],
    [9, 7, 5, 3, 1]
]

for parbaude in parbaudes:
    print("\n Sakotnējais saraksts", parbaude)
    bubble_sort(parbaude)
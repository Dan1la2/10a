"""1. uzdevums. Bibliotēkas grāmatu krājums (7 punkti)

Dots uzdevuma apraksts. Papildini klasi GramatuNoliktava, lai tā varētu uzskaitīt vienas grāmatas eksemplāru skaitu.
Klases konstruktorā saglabā grāmatas nosaukumu un eksemplāru skaitu.
Izveido metodes:
• pievienot(skaits) – palielina eksemplāru skaitu;
• izsniegt(skaits) – ja eksemplāru pietiek, samazina skaitu; ja nepietiek, izvada “Nepietiek eksemplāru”;
• paradit_info() – izvada grāmatas nosaukumu un pašreizējo eksemplāru skaitu.
Izpildi doto scenāriju.

class GramatuNoliktava:
    def __init__(self, nosaukums, daudzums):
        # papildini konstruktoru un metodes
        pass

gramatas = GramatuNoliktava("Python pamati", 12)
gramatas.pievienot(3)
gramatas.izsniegt(5)
gramatas.paradit_info()
Ieraksti pilnu klases definīciju un dotā scenārija izpildes rezultātu.

Obligāta prasība: kodā pievieno jēgpilnus komentārus, kas paskaidro klases un metožu uzdevumu, kā arī būtisko darbību loģiku. Komentāri tiek vērtēti atsevišķi.

Atbildes teksts Jautājums 1 

"""

"""
class GramatuNoliktava:
    def __init__(self, gramatas , daudzums):
        #saglaba gramatas nosaukumu
        self.gramatas = gramatas
        self.daudzums = daudzums


    def pievienot(self, skaits): #pievieno gramatas 
        self.daudzums += skaits

    def izsniegt(self, skaits): #izsnieg gramatas
        if self.daudzums >= skaits:   #parbauda vai pietiek bumbas
            self.daudzums -= skaits #atņem skaitu
        else:print("Ne pietiek gramatas") 

    def paradit_info(self): 
        print(self.daudzums, self.gramatas)  #parada info



gramatas = GramatuNoliktava("Python pamati", 12) #saraksts
gramatas.pievienot(3) #pievieno 3
gramatas.izsniegt(5) #atņem 5
gramatas.paradit_info() 


"""

"""
Dots saraksts: [104, 215, 307, 412, 518]. Meklējamā vērtība: 412.

Izveido funkciju meklet(saraksts, meklejamais), kas ar for ciklu secīgi pārbauda saraksta elementus.

Ja vērtība atrasta, funkcija atgriež tās indeksu; ja nav atrasta, atgriež -1.

Obligāta prasība: pievieno jēgpilnus komentārus, kas paskaidro meklēšanas darbību. Komentāri tiek vērtēti atsevišķi.

"""
saraksts = [104, 215, 307, 412, 518]
def meklet(saraksts, meklejamais): #izej cauri cikla
    for i in range(len(saraksts)):
            if saraksts[i] == meklejamais:
                 return i
    return -1

print(meklet(saraksts, 412))
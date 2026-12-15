#Dots uzdevuma apraksts. Papildini klasi SportaInventars, lai tā varētu uzskaitīt sporta inventāra vienību skaitu.
#Klases konstruktorā saglabā inventāra nosaukumu un vienību skaitu.
#Izveido metodes:
#• pievienot(skaits) – palielina vienību skaitu;
#• izsniegt(skaits) – ja vienību pietiek, samazina skaitu; ja nepietiek, izvada “Nepietiek inventāra”;
#• paradit_info() – izvada inventāra nosaukumu un pašreizējo vienību skaitu.
#Izpildi doto scenāriju.

#class SportaInventars:
#    def __init__(self, inventara_nosaukums, daudzums):
        # papildini konstruktoru un metodes
#        pass

#inventars = SportaInventars("Basketbola bumbas", 20)
#inventars.pievienot(4)
#inventars.izsniegt(7)
#inventars.paradit_info()
#Ieraksti pilnu klases definīciju un dotā scenārija izpildes rezultātu.


#UZD 1


class SportaInventars:
    def __init__(self, inventara_nosaukums , daudzums):
        #saglaba inventara nosaukumu
        self.inventara_nosaukums = inventara_nosaukums
        self.daudzums = daudzums


    def pievienot(self, skaits):
        self.daudzums += skaits

    def izsniegt(self, skaits):
        if self.daudzums >= skaits:   #parbauda vai pietiek bumbas
            self.daudzums -= skaits #atņem skaitu
        else:print("Ne pietiek sporta inventara") 

    def paradit_info(self):
        print(self.daudzums, self.inventara_nosaukums)  #parada info



inventars = SportaInventars("Basketbola bumbas", 20)
inventars.pievienot(4)
inventars.izsniegt(7)
inventars.paradit_info()



inventars = SportaInventars("Basketbola bumbas", 20)






"""
Dots saraksts: [108, 226, 319, 407, 526]. Meklējamā vērtība: 407.

Izveido funkciju meklet(saraksts, meklejamais), kas ar for ciklu secīgi pārbauda saraksta elementus. Ja vērtība atrasta, funkcija atgriež tās indeksu; ja nav atrasta, atgriež -1.

Obligāta prasība: pievieno jēgpilnus komentārus, kas paskaidro meklēšanas darbību. Komentāri tiek vērtēti atsevišķi.
"""

saraksts = [108, 226, 319, 407, 526]
def meklet(saraksts, meklejamais):
    for i in range(len(saraksts)):
            if saraksts[i] == meklejamais:
                 return i
    return -1

print(meklet(saraksts, 407))
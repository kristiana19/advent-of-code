# barve so zapisane v istem vrstnem redu kot v nalogi
VZOREC_BARV = "roygbv"


def preberi_navodila(ime_datoteke):
    # preberemo navodila in odstranimo znak za novo vrstico na koncu
    with open(ime_datoteke, encoding="utf-8") as datoteka:
        return datoteka.read().strip()


def izracunaj_premik(trenutni_indeks, ciljni_indeks):
    # razlika pove, koliko korakov je do cilja v trenutnem vzorcu
    premik = ciljni_indeks - trenutni_indeks

    # ce je cilj na istem indeksu ali za robotom, je naslednja
    # tocka te barve v naslednji ponovitvi vzorca
    if premik <= 0:
        premik += len(VZOREC_BARV)

    return premik


def prvi_del(navodila):
    # robot zacne na rdeci tocki, ki je na indeksu 0
    trenutni_indeks = 0
    skupna_razdalja = 0

    for ciljna_barva in navodila:
        # poiscemo indeks ciljne barve v vzorcu
        ciljni_indeks = VZOREC_BARV.index(ciljna_barva)

        # pristejemo premik in si zapomnimo, na kateri barvi smo
        skupna_razdalja += izracunaj_premik(trenutni_indeks, ciljni_indeks)
        trenutni_indeks = ciljni_indeks

    return skupna_razdalja


def drugi_del(navodila):
    # za vsako barvo hranimo stevilo se neporabljenih navodil
    preostala_navodila = {}

    for barva in VZOREC_BARV:
        preostala_navodila[barva] = 0

    for barva in navodila:
        preostala_navodila[barva] += 1

    # robot zacne na rdeci tocki, ki je na indeksu 0
    trenutni_indeks = 0
    skupna_razdalja = 0

    # v vsakem krogu porabimo eno navodilo
    for _ in range(len(navodila)):
        najdaljsi_premik = 0
        izbrani_indeks = trenutni_indeks

        # preverimo vse barve, za katere imamo se navodila
        for ciljni_indeks, barva in enumerate(VZOREC_BARV):
            if preostala_navodila[barva] == 0:
                continue

            premik = izracunaj_premik(trenutni_indeks, ciljni_indeks)

            # zapomnimo si barvo, do katere je najdlje
            if premik > najdaljsi_premik:
                najdaljsi_premik = premik
                izbrani_indeks = ciljni_indeks

        # porabimo izbrano navodilo in posodobimo položaj robota
        izbrana_barva = VZOREC_BARV[izbrani_indeks]
        preostala_navodila[izbrana_barva] -= 1
        skupna_razdalja += najdaljsi_premik
        trenutni_indeks = izbrani_indeks

    return skupna_razdalja


def glavni_program():
    navodila = preberi_navodila("vhod.txt")
    print("Prvi del:", prvi_del(navodila))
    print("Drugi del:", drugi_del(navodila))

if __name__ == "__main__":
    glavni_program()
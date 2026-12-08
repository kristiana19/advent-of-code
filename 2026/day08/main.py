from math import isqrt

def preberi_vhod(ime_datoteke):
    # preberemo vrednost za vsako oznako v vhodni datoteki
    podatki = {}

    with open(ime_datoteke, encoding="utf-8") as datoteka:
        for vrstica in datoteka:
            vrstica = vrstica.strip()

            if not vrstica:
                continue

            oznaka, vrednost = vrstica.split(":", 1)
            podatki[oznaka.strip()] = vrednost.strip()

    zacetni_niz = podatki["Seed"]
    zacetek_gesla = int(podatki["Password start"])
    dolzina_gesla = int(podatki["Password length"])

    return zacetni_niz, zacetek_gesla, dolzina_gesla


def podaljsaj_niz(zacetni_niz, potrebna_dolzina):
    # crke shranimo v seznam, da jih lahko dodajamo na konec
    crke = list(zacetni_niz)
    korak = 1

    while len(crke) < potrebna_dolzina:
        # v koraku n zacnemo pri n-ti crki in vzamemo n crk
        zacetni_indeks = korak - 1
        koncni_indeks = zacetni_indeks + korak
        izbrane_crke = crke[zacetni_indeks:koncni_indeks]

        # obrnemo kopijo izbranih crk in jo dodamo na konec
        izbrane_crke.reverse()
        crke.extend(izbrane_crke)

        korak += 1

    return crke

def poisci_crko(zacetni_niz, indeks):
    dolzina_zacetnega_niza = len(zacetni_niz)

    while indeks >= dolzina_zacetnega_niza:
        # prva dodana crka ima med vsemi dodanimi crkami indeks 0
        indeks_med_dodanimi = indeks - dolzina_zacetnega_niza

        # iz vsote 1 + 2 + ... izracunamo, v katerem koraku
        # je bila iskana crka dodana. isqrt racuna brez priblizkov
        korak = (1 + isqrt(8 * indeks_med_dodanimi + 1)) // 2

        # pred tem korakom smo dodali 1 + 2 + ... + (korak - 1) crk
        dodanih_prej = (korak - 1) * korak // 2
        indeks_v_bloku = indeks_med_dodanimi - dodanih_prej

        # v koraku n kopiramo indekse od n - 1 do 2 * n - 2
        # ker je blok obrnjen, stejemo od zadnjega indeksa nazaj
        zadnji_indeks_izvora = 2 * korak - 2
        indeks = zadnji_indeks_izvora - indeks_v_bloku

    return zacetni_niz[indeks]



def prvi_del(zacetni_niz, zacetek_gesla, dolzina_gesla):
    # polozaj prve crke gesla pretvorimo v Pythonov indeks
    zacetni_indeks = zacetek_gesla - 1
    koncni_indeks = zacetni_indeks + dolzina_gesla

    # niz mora biti dovolj dolg, da vsebuje tudi zadnjo crko gesla
    crke = podaljsaj_niz(zacetni_niz, koncni_indeks)
    return "".join(crke[zacetni_indeks:koncni_indeks])


def drugi_del(zacetni_niz, zacetek_gesla, dolzina_gesla):
    # pristejemo zamik in polozaj pretvorimo v Pythonov indeks
    zacetni_indeks = zacetek_gesla + 100_000_000_000_000 - 1
    koncni_indeks = zacetni_indeks + dolzina_gesla

    crke_gesla = []

    for indeks in range(zacetni_indeks, koncni_indeks):
        crke_gesla.append(poisci_crko(zacetni_niz, indeks))

    return "".join(crke_gesla)


def glavni_program():
    zacetni_niz, zacetek_gesla, dolzina_gesla = preberi_vhod("vhod.txt")

    print("Prvi del:", prvi_del(zacetni_niz, zacetek_gesla, dolzina_gesla))
    print("Drugi del:", drugi_del(zacetni_niz, zacetek_gesla, dolzina_gesla))


if __name__ == "__main__":
    glavni_program()
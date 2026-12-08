from collections import deque
from fractions import Fraction


def preberi_povezave(ime_datoteke):
    # za vsako luc hranimo mnozico njenih sosedov
    povezave = {}

    with open(ime_datoteke, encoding="utf-8") as datoteka:
        for vrstica in datoteka:
            vrstica = vrstica.strip()

            if not vrstica:
                continue

            zapis_luci, zapis_sosedov = vrstica.split("-", 1)
            luc = int(zapis_luci)

            if luc not in povezave:
                povezave[luc] = set()

            if not zapis_sosedov:
                continue

            for zapis_soseda in zapis_sosedov.split(","):
                sosed = int(zapis_soseda)

                if sosed not in povezave:
                    povezave[sosed] = set()

                # vsaka zica povezuje luci v obe smeri
                povezave[luc].add(sosed)
                povezave[sosed].add(luc)

    return povezave


def poisci_vogale(povezave):
    # vogalna luc ima natanko dva soseda
    vogali = []

    for luc, sosedi in povezave.items():
        if len(sosedi) == 2:
            vogali.append(luc)

    return vogali


def izracunaj_razdalje(povezave, zacetna_luc):
    # v slovar shranjujemo najkrajso razdaljo do vsake luci
    razdalje = {zacetna_luc: 0}
    cakalna_vrsta = deque([zacetna_luc])

    while cakalna_vrsta:
        luc = cakalna_vrsta.popleft()

        for sosed in povezave[luc]:
            if sosed in razdalje:
                continue

            # do soseda potrebujemo en korak vec kot do trenutne luci
            razdalje[sosed] = razdalje[luc] + 1
            cakalna_vrsta.append(sosed)

    return razdalje


def prvi_del(povezave):
    # ce je v mrezi ena sama luc, je ta tudi sredinska
    if len(povezave) == 1:
        return next(iter(povezave))

    razdalje_od_vogalov = []

    for vogal in poisci_vogale(povezave):
        razdalje_od_vogalov.append(izracunaj_razdalje(povezave, vogal))

    for luc in povezave:
        razdalje_do_vogalov = set()

        for razdalje in razdalje_od_vogalov:
            razdalje_do_vogalov.add(razdalje[luc])

        # sredinska luc je enako oddaljena od vseh stirih vogalov
        if len(razdalje_do_vogalov) == 1:
            return luc

    raise ValueError("Mreža nima sredinske luči.")


def sestavi_mrezo(povezave):
    # prvi vogal postavimo na (0, 0)
    vogali = poisci_vogale(povezave)
    prvi_vogal = vogali[0]
    razdalje_od_prvega = izracunaj_razdalje(povezave, prvi_vogal)

    # najblizji drugi vogal je oddaljen za dolzino ene stranice
    drugi_vogal = min(vogali[1:], key=razdalje_od_prvega.get)
    dolzina_stranice = razdalje_od_prvega[drugi_vogal]
    razdalje_od_drugega = izracunaj_razdalje(povezave, drugi_vogal)

    polozaji = {}

    for luc in povezave:
        od_prvega = razdalje_od_prvega[luc]
        od_drugega = razdalje_od_drugega[luc]

        # iz razdalj do dveh sosednjih vogalov dobimo stolpec in vrstico
        stolpec = (od_prvega - od_drugega + dolzina_stranice) // 2
        vrstica = od_prvega - stolpec
        polozaji[luc] = (stolpec, vrstica)

    return polozaji


def drugi_del(povezave, znane_koordinate, ciljna_luc):
    polozaji = sestavi_mrezo(povezave)

    stolpec_1, vrstica_1 = polozaji[1]
    stolpec_2, vrstica_2 = polozaji[2]
    stolpec_3, vrstica_3 = polozaji[3]
    ciljni_stolpec, ciljna_vrstica = polozaji[ciljna_luc]

    # v nasi mrezi izracunamo premike od luci 1 do luci 2, 3 in cilja
    premik_2_x = stolpec_2 - stolpec_1
    premik_2_y = vrstica_2 - vrstica_1
    premik_3_x = stolpec_3 - stolpec_1
    premik_3_y = vrstica_3 - vrstica_1
    premik_cilja_x = ciljni_stolpec - stolpec_1
    premik_cilja_y = ciljna_vrstica - vrstica_1

    # izracunamo, koliko vsakega premika potrebujemo, da pridemo do cilja
    # fraction ohrani tocne vrednosti pri deljenju
    determinanta = premik_2_x * premik_3_y - premik_2_y * premik_3_x

    delez_2 = Fraction(
        premik_cilja_x * premik_3_y - premik_cilja_y * premik_3_x,
        determinanta,
    )
    delez_3 = Fraction(
        premik_2_x * premik_cilja_y - premik_2_y * premik_cilja_x,
        determinanta,
    )

    # ista deleza uporabimo na premikih med dejanskimi koordinatami
    x_1, y_1 = znane_koordinate[1]
    x_2, y_2 = znane_koordinate[2]
    x_3, y_3 = znane_koordinate[3]

    x = x_1 + delez_2 * (x_2 - x_1) + delez_3 * (x_3 - x_1)
    y = y_1 + delez_2 * (y_2 - y_1) + delez_3 * (y_3 - y_1)

    return x, y


def glavni_program():
    povezave = preberi_povezave("vhod.txt")

    print("Prvi del:", prvi_del(povezave))

    znane_koordinate = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    x, y = drugi_del(povezave, znane_koordinate, 2026)
    print(f"Drugi del: {x},{y}")


if __name__ == "__main__":
    glavni_program()
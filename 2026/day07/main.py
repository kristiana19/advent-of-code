from fractions import Fraction


def preberi_koordinati(zapis):
    zapis_x, zapis_y = zapis.split(",")
    return int(zapis_x), int(zapis_y)


def preberi_enacbe(ime_datoteke):
    enacbe = []

    with open(ime_datoteke, encoding="utf-8-sig") as datoteka:
        for vrstica in datoteka:
            besede = vrstica.split()

            if not besede:
                continue

            ime = besede[0]

            if besede[2] == "at":
                # A is at x,y pomeni A = (x, y).
                cleni = [(ime, 1)]
                x, y = preberi_koordinati(besede[3])

            elif besede[2] == "between":
                # Z is between A and B pomeni 2 * Z - A - B = 0.
                cleni = [(ime, 2), (besede[3], -1), (besede[5], -1)]
                x, y = 0, 0

            else:
                # B is dx,dy from A pomeni B - A = (dx, dy).
                cleni = [(ime, 1), (besede[4], -1)]
                x, y = preberi_koordinati(besede[2])

            enacbe.append((cleni, x, y))

    return enacbe


def izberi_povezane_enacbe(enacbe, cilj):
    # za vsako lokacijo si zapomnimo, v katerih enacbah nastopa
    enacbe_po_lokacijah = {}

    for stevilka, (cleni, _, _) in enumerate(enacbe):
        for ime, _ in cleni:
            enacbe_po_lokacijah.setdefault(ime, set()).add(stevilka)

    najdene_enacbe = set()
    pregledane_lokacije = {cilj}
    lokacije_za_pregled = [cilj]

    while lokacije_za_pregled:
        ime = lokacije_za_pregled.pop()

        for stevilka in enacbe_po_lokacijah.get(ime, ()):
            if stevilka in najdene_enacbe:
                continue

            najdene_enacbe.add(stevilka)
            cleni, _, _ = enacbe[stevilka]

            for sosednja_lokacija, _ in cleni:
                if sosednja_lokacija not in pregledane_lokacije:
                    pregledane_lokacije.add(sosednja_lokacija)
                    lokacije_za_pregled.append(sosednja_lokacija)

    return [enacbe[stevilka] for stevilka in sorted(najdene_enacbe)]


def poisci_lokacijo(enacbe, cilj):
    # cilj izlocamo zadnji, da lahko druge enacbe najprej odstranijo
    # cim vec preostalih neznank
    shranjene_enacbe = {}

    for cleni, x, y in izberi_povezane_enacbe(enacbe, cilj):
        koeficienti = {}

        for ime, koeficient in cleni:
            koeficienti[ime] = koeficienti.get(ime, 0) + koeficient

            if koeficienti[ime] == 0:
                del koeficienti[ime]

        # z ulomki racunamo tocno tudi, ce je sredina med celima steviloma
        x = Fraction(x)
        y = Fraction(y)

        while koeficienti:
            ime = min(koeficienti, key=lambda lokacija: (lokacija == cilj, lokacija))
            faktor = koeficienti[ime]

            if ime not in shranjene_enacbe:
                # enacbo delimo tako, da ima izbrana neznanka koeficient 1
                urejeni_koeficienti = {}

                for lokacija, koeficient in koeficienti.items():
                    urejeni_koeficienti[lokacija] = Fraction(koeficient) / faktor

                shranjene_enacbe[ime] = (urejeni_koeficienti, x / faktor, y / faktor)
                break

            # z ze shranjeno enacbo odstranimo izbrano neznanko
            stari_koeficienti, stari_x, stari_y = shranjene_enacbe[ime]

            for lokacija, koeficient in stari_koeficienti.items():
                novi_koeficient = koeficienti.get(lokacija, 0) - faktor * koeficient

                if novi_koeficient == 0:
                    koeficienti.pop(lokacija, None)
                else:
                    koeficienti[lokacija] = novi_koeficient

            x -= faktor * stari_x
            y -= faktor * stari_y

        else:
            if x != 0 or y != 0:
                raise ValueError(f"Navodila, povezana z {cilj}, si nasprotujejo.")

    if cilj not in shranjene_enacbe:
        raise ValueError(f"Vhod ne določa enoličnih koordinat za {cilj}.")

    _, x, y = shranjene_enacbe[cilj]
    return x, y


def prvi_del(enacbe):
    return poisci_lokacijo(enacbe, "SHOVEL")


def drugi_del(enacbe):
    return poisci_lokacijo(enacbe, "X")


def glavni_program():
    enacbe = preberi_enacbe("vhod.txt")

    x, y = prvi_del(enacbe)
    print(f"Prvi del: {x},{y}")

    try:
        x, y = drugi_del(enacbe)
        print(f"Drugi del: {x},{y}")
    except ValueError as napaka:
        print(f"Drugi del: {napaka}")


if __name__ == "__main__":
    glavni_program()
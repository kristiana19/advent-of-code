def preberi_zemljevid(ime_datoteke):
    # vsako neprazno vrstico zemljevida shranimo kot niz znakov
    zemljevid = []

    with open(ime_datoteke, encoding="utf-8") as datoteka:
        for vrstica in datoteka:
            vrstica = vrstica.strip()

            if vrstica:
                zemljevid.append(vrstica)

    return zemljevid


def prvi_del(zemljevid):
    visina = len(zemljevid)
    sirina = len(zemljevid[0])
    stevilo_kvadratov = 0

    # pregledamo vsa polja na zemljevidu
    for vrstica in range(visina):
        for stolpec in range(sirina):
            # za zgornji levi vogal potrebujemo drevo
            if zemljevid[vrstica][stolpec] != "#":
                continue

            # razmik omejimo tako, da vsi vogali ostanejo na zemljevidu
            koraki_navzdol = visina - 1 - vrstica
            koraki_desno = sirina - 1 - stolpec
            najvecji_razmik = min(koraki_navzdol, koraki_desno)

            for razmik in range(1, najvecji_razmik + 1):
                spodnja_vrstica = vrstica + razmik
                desni_stolpec = stolpec + razmik

                # preverimo, ali so drevesa tudi v preostalih treh vogalih
                if (
                    zemljevid[vrstica][desni_stolpec] == "#"
                    and zemljevid[spodnja_vrstica][stolpec] == "#"
                    and zemljevid[spodnja_vrstica][desni_stolpec] == "#"
                ):
                    stevilo_kvadratov += 1

    return stevilo_kvadratov


def drugi_del(zemljevid):
    # v mnozico shranimo polozaje dreves, da lahko hitro preverimo vogale
    drevesa = set()

    for vrstica, znaki in enumerate(zemljevid):
        for stolpec, znak in enumerate(znaki):
            if znak == "#":
                drevesa.add((vrstica, stolpec))

    stevilo_najdb = 0

    # vsak usmerjen par razlicnih dreves obravnavamo kot stranico
    for prva_vrstica, prvi_stolpec in drevesa:
        for druga_vrstica, drugi_stolpec in drevesa:
            if (prva_vrstica, prvi_stolpec) == (druga_vrstica, drugi_stolpec):
                continue

            premik_vrstic = druga_vrstica - prva_vrstica
            premik_stolpcev = drugi_stolpec - prvi_stolpec

            # premik zasukamo za 90° v smeri urinega kazalca
            zasuk_vrstic = premik_stolpcev
            zasuk_stolpcev = -premik_vrstic

            # zasukani premik pristejemo obema krajiscema stranice
            tretji_vogal = (
                druga_vrstica + zasuk_vrstic,
                drugi_stolpec + zasuk_stolpcev,
            )
            cetrti_vogal = (
                prva_vrstica + zasuk_vrstic,
                prvi_stolpec + zasuk_stolpcev,
            )

            if tretji_vogal in drevesa and cetrti_vogal in drevesa:
                stevilo_najdb += 1

    # vsak kvadrat smo nasli po enkrat za vsako od stirih stranic
    return stevilo_najdb // 4


def glavni_program():
    zemljevid = preberi_zemljevid("vhod.txt")
    print("Prvi del:", prvi_del(zemljevid))
    print("Drugi del:", drugi_del(zemljevid))


if __name__ == "__main__":
    glavni_program()
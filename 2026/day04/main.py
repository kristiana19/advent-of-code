def preberi_crtne_kode(ime_datoteke):
    # vsaka neprazna vrstica vsebuje eno crtno kodo
    crtne_kode = []

    with open(ime_datoteke, encoding="utf-8") as datoteka:
        for vrstica in datoteka:
            vrstica = vrstica.strip()

            if vrstica:
                crtne_kode.append(vrstica)

    return crtne_kode


def vzorec_ustreza(crtna_koda, dolzina_vzorca):
    # none pomeni, da na tem mestu se nimamo dolocene barve
    vzorec = [None] * dolzina_vzorca

    for indeks, barva in enumerate(crtna_koda):
        # vprasaj lahko nadomestimo s katerokoli barvo
        if barva == "?":
            continue

        mesto_v_vzorcu = indeks % dolzina_vzorca

        if vzorec[mesto_v_vzorcu] is None:
            # prva znana barva doloci barvo na tem mestu vzorca
            vzorec[mesto_v_vzorcu] = barva
        elif vzorec[mesto_v_vzorcu] != barva:
            # dve razlicni znani barvi zahtevata isto mesto v vzorcu
            return False

    return True


def najkrajsa_dolzina_vzorca(crtna_koda):
    # prva dolzina, ki ustreza, je tudi najkrajsa
    for dolzina_vzorca in range(1, len(crtna_koda) + 1):
        if vzorec_ustreza(crtna_koda, dolzina_vzorca):
            return dolzina_vzorca


def prvi_del(crtne_kode):
    skupno_stevilo_navodil = 0

    # tiskalnik za vsako kodo potrebuje svoj vzorec
    for crtna_koda in crtne_kode:
        skupno_stevilo_navodil += najkrajsa_dolzina_vzorca(crtna_koda)

    return skupno_stevilo_navodil


def drugi_del(crtne_kode):
    # vse vrstice zdruzimo v eno crtno kodo brez locil
    dolga_crtna_koda = "".join(crtne_kode)

    # poiscemo najkrajsi vzorec za celotno zdruzeno kodo
    return najkrajsa_dolzina_vzorca(dolga_crtna_koda)


def glavni_program():
    crtne_kode = preberi_crtne_kode("vhod.txt")
    print("Prvi del:", prvi_del(crtne_kode))
    print("Drugi del:", drugi_del(crtne_kode))


if __name__ == "__main__":
    glavni_program()
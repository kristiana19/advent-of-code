from collections import deque


def preberi_gumbe(ime_datoteke):
    with open(ime_datoteke, encoding="utf-8") as datoteka:
        zapisi_gumbov = datoteka.read().split()

    # z vsakega gumba odstranimo oglate oklepaje
    gumbi = []

    for zapis in zapisi_gumbov:
        gumbi.append(zapis[1:-1])

    return gumbi


def pritisni_gumb(vrednost, gumb):
    # celostevilsko deljenje z 10 odstrani zadnjo stevko
    if gumb == "bksp":
        return vrednost // 10

    if gumb == "oct":
        # osmiske stevke preberemo kot navadno decimalno stevilo
        osmisko_besedilo = format(vrednost, "o")
        return int(osmisko_besedilo)

    if gumb.startswith("*"):
        mnozitelj = int(gumb[1:])
        return vrednost * mnozitelj

    if gumb.startswith("/"):
        delitelj = int(gumb[1:])
        return vrednost // delitelj

    if "->" in gumb:
        stari_zapis, novi_zapis = gumb.split("->")
        besedilo = str(vrednost).replace(stari_zapis, novi_zapis)
        return int(besedilo)

    # stevilski gumb pripisemo na desno stran prikazane vrednosti
    if vrednost == 0:
        return int(gumb)

    return int(str(vrednost) + gumb)


def prvi_del(gumbi):
    # pred prvim pritiskom je na zaslonu samo 0
    trenutne_vrednosti = {0}
    dosegljive_vrednosti = {0}

    for _ in range(3):
        naslednje_vrednosti = set()

        # za vsako vrednost iz prejsnjega kroga preizkusimo vse gumbe
        for vrednost in trenutne_vrednosti:
            for gumb in gumbi:
                nova_vrednost = pritisni_gumb(vrednost, gumb)
                naslednje_vrednosti.add(nova_vrednost)

        # rezultate dodamo v skupno mnozico in nadaljujemo z novim krogom
        dosegljive_vrednosti.update(naslednje_vrednosti)
        trenutne_vrednosti = naslednje_vrednosti

    return sum(dosegljive_vrednosti)


def drugi_del(gumbi):
    # zacetno vrednost ze poznamo in jo dodamo v vrsto za pregled
    dosegljive_vrednosti = {0}
    cakalna_vrsta = deque([0])

    while cakalna_vrsta:
        # iz zacetka vrste vzamemo naslednjo vrednost za pregled
        vrednost = cakalna_vrsta.popleft()

        for gumb in gumbi:
            nova_vrednost = pritisni_gumb(vrednost, gumb)

            # ce rezultat preseze stiri stevke, zaslon ostane enak
            if nova_vrednost > 9999:
                continue

            # isto vrednost pregledamo samo enkrat
            if nova_vrednost in dosegljive_vrednosti:
                continue

            dosegljive_vrednosti.add(nova_vrednost)
            cakalna_vrsta.append(nova_vrednost)

    return sum(dosegljive_vrednosti)


def glavni_program():
    gumbi = preberi_gumbe("vhod.txt")

    print("Prvi del:", prvi_del(gumbi))
    print("Drugi del:", drugi_del(gumbi))


if __name__ == "__main__":
    glavni_program()
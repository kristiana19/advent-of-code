# --- Day 1: Dusty Shed ---

def preberi_oznake(ime_datoteke):
    oznake = []

    with open(ime_datoteke, encoding="utf-8") as datoteka:
        for vrstica in datoteka:
            vrstica = vrstica.strip()

            # prazne vrstice preskočimo
            if vrstica == "":
                continue

            oznake.append(int(vrstica))

    return oznake


def prestej_pojavitve(oznake):
    # ključ v slovarju je oznaka, vrednost pa število njenih pojavitev
    pojavitve = {}

    for oznaka in oznake:
        if oznaka not in pojavitve:
            pojavitve[oznaka] = 0

        pojavitve[oznaka] += 1

    return pojavitve


def prvi_del(pojavitve):
    # oznake razvrstimo po številu pojavitev, od največ do najmanj
    razvrscene_oznake = sorted(pojavitve, key=pojavitve.get, reverse=True)

    # vzamemo prve tri oznake in jih pomnožimo
    tri_najpogostejse_oznake = razvrscene_oznake[:3]
    zmnozek = 1

    for oznaka in tri_najpogostejse_oznake:
        zmnozek *= oznaka

    return zmnozek


def drugi_del(pojavitve):
    # oznake razvrstimo po številu pojavitev, od najmanj do največ
    razvrscene_oznake = sorted(pojavitve, key=pojavitve.get)

    # prve tri oznake imajo najmanj pojavitev
    tri_najredkejse_oznake = razvrscene_oznake[:3]

    # pomnožimo oznake, na primer 55, 45 in 78
    zmnozek = 1

    for oznaka in tri_najredkejse_oznake:
        zmnozek *= oznaka

    return zmnozek


def glavni_program():
    oznake = preberi_oznake("vhod.txt")
    pojavitve = prestej_pojavitve(oznake)

    print("Prvi del:", prvi_del(pojavitve))
    print("Drugi del:", drugi_del(pojavitve))


if __name__ == "__main__":
    glavni_program()
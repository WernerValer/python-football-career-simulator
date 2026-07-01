import random


def karier_kezdes():
    print("--- Játékos létrehozása ---")
    nev = input("Kérem adja meg a játékosa nevét: ").lower()
    csapat = input("Kérem adja meg, melyik csapatba szeretne igazolni: ").lower()

    print("")
    print("GRATULÁLOK!")
    print(f"Sikeresen leigazolt a(z) {csapat} csapathoz. Sok sikert a klubnál!")
    print("")

    return nev, csapat


def jatekos_statisztika(nev, csapat):
    jatekos = {
        "nev": nev,
        "csapat": csapat,
        "szezon": 1,
        "gol": 0,
        "assziszt": 0,
        "meccs": 0,
        "forma": 0,
        "ertek": 0,
        "energia": 100
    }

    return jatekos


def szezon_hossz_bekeres():
    szezon_nap = int(input("Kérem adja meg, hány napból álljon a szezon: "))

    while szezon_nap > 40:
        print("Túl hosszú szezont adtál meg.")
        szezon_nap = int(input("Kérem adja meg, hány napból álljon a szezon: "))

    return szezon_nap


def game():
    merkozes = []

    szituaciok = ["gol", "assziszt", "serules", "kimaradt helyzet"]

    # Reálisabb esélyek:
    # gól és assziszt ritkább, sérülés is ritkább
    esely = [8, 6, 2, 984]

    for i in range(1, 91):
        egy_esemeny = random.choices(szituaciok, weights=esely)[0]

        esemeny = {
            "perc": i,
            "esemeny": egy_esemeny
        }

        merkozes.append(esemeny)

        if esemeny["esemeny"] == "gol":
            print(f"Gólt rúgtál a {i}. percben")

        elif esemeny["esemeny"] == "assziszt":
            print(f"Asszisztot adtál a {i}. percben")

    return merkozes


def gol_szamlalo(merkozes, jatekos):
    meccs_gol = 0

    for i in merkozes:
        if i["esemeny"] == "gol":
            jatekos["gol"] += 1
            meccs_gol += 1

    print("Ennyi gólt rúgtál a meccsen:", meccs_gol)


def assziszt_szamlalo(merkozes, jatekos):
    assziszt = 0

    for i in merkozes:
        if i["esemeny"] == "assziszt":
            jatekos["assziszt"] += 1
            assziszt += 1

    print("Ennyi asszisztot adtál a meccsen:", assziszt)


def edzes(jatekos):
    # Energia csökken 5-tel, de 0 alá nem mehet
    jatekos["energia"] = max(0, jatekos["energia"] - 5)

    edzesek = (
        "Futás",
        "Kapuralövés",
        "Rögzített szituációk gyakorlása",
        "Labdavezetés",
        "Egy új csel megtanulása"
    )

    egy_edzes = random.choice(edzesek)

    print("Mai napon edzésed van.")
    print("A mai edzésen ezt végezted el:", egy_edzes)
    print("Jelenlegi energiád:", jatekos["energia"])

    return egy_edzes


def ellenfelek(jatekos):
    # Energia csökken 10-zel, de 0 alá nem mehet
    jatekos["energia"] = max(0, jatekos["energia"] - 10)

    ellenfelek_lista = (
        "Bayern",
        "Dortmund",
        "Real Madrid",
        "Barcelona",
        "Atletico Madrid",
        "PSG",
        "Juventus"
    )

    egy_meccs = random.choice(ellenfelek_lista)

    print("Az ellenfeled:", egy_meccs)
    print("Jelenlegi energiád:", jatekos["energia"])

    return egy_meccs


def energiad(jatekos):
    print("Ma regenerációs nap van.")
    print("Energiád:", jatekos["energia"])

    if jatekos["energia"] < 70:
        jatekos["energia"] += 20
        print("Pihentél, ezért kaptál 20 energiapontot.")

    if jatekos["energia"] > 100:
        jatekos["energia"] = 100

    print("Jelenlegi energiád:", jatekos["energia"])


def ertek(jatekos):
    csapat = jatekos["csapat"]

    if csapat == "arsenal":
        jatekos["ertek"] += 100000

    elif csapat == "barcelona":
        jatekos["ertek"] += 500000

    elif csapat == "real madrid":
        jatekos["ertek"] += 500000

    elif csapat == "juventus":
        jatekos["ertek"] += 25000

    else:
        jatekos["ertek"] += 5000

    return jatekos["ertek"]


def fejlodes(egy_edzes, jatekos):
    if egy_edzes == "Futás":
        jatekos["forma"] += 25
        print("Ezért +25 formapontot kaptál.")

    elif egy_edzes == "Kapuralövés":
        jatekos["forma"] += 15
        print("Ezért +15 formapontot kaptál.")

    elif egy_edzes == "Rögzített szituációk gyakorlása":
        jatekos["forma"] += 5
        print("Ezért +5 formapontot kaptál.")

    elif egy_edzes == "Labdavezetés":
        jatekos["forma"] += 20
        print("Ezért +20 formapontot kaptál.")

    elif egy_edzes == "Egy új csel megtanulása":
        jatekos["forma"] += 30
        print("Ezért +30 formapontot kaptál.")

    else:
        print("Kihagytad az edzést.")

    return jatekos["forma"]


def szezon_vege():
    print("")
    print("--- VÉGE A SZEZONNAK ---")
    print("Most egy kis pihenés következik. Sok sikert a következő szezonhoz!")


def fajlba_iras(jatekos):
    with open("Karrier.txt", "w", encoding="utf-8") as fajl:
        fajl.write("--- KARRIER STATISZTIKA ---\n\n")

        fajl.write(f"Játékos neve: {jatekos['nev']}\n")
        fajl.write(f"Csapat: {jatekos['csapat']}\n")
        fajl.write(f"Szezonok száma: {jatekos['szezon']}\n")
        fajl.write(f"Lejátszott meccsek: {jatekos['meccs']}\n")
        fajl.write(f"Gólok: {jatekos['gol']}\n")
        fajl.write(f"Asszisztok: {jatekos['assziszt']}\n")
        fajl.write(f"Forma: {jatekos['forma']}\n")
        fajl.write(f"Piaci érték: {jatekos['ertek']} €\n")
        fajl.write(f"Energia: {jatekos['energia']}\n")

        fajl.write("\n--- SZEZON ÉRTÉKELÉS ---\n")

        if jatekos["gol"] >= 30:
            fajl.write("Legendás karriered van, rengeteg gólt szereztél.\n")
        elif jatekos["gol"] >= 10:
            fajl.write("Remek teljesítményt nyújtottál, sok gólt szereztél.\n")
        elif jatekos["gol"] >= 5:
            fajl.write("Jó teljesítményt nyújtottál, hasznos voltál a csapatnak.\n")
        else:
            fajl.write("Kevés gólt szereztél, van még hova fejlődni.\n")

        if jatekos["assziszt"] >= 20:
            fajl.write("Kiemelkedően jól szolgáltad ki a társaidat.\n")
        elif jatekos["assziszt"] >= 10:
            fajl.write("Nagyon jól passzoltál, sok asszisztot adtál.\n")
        elif jatekos["assziszt"] >= 5:
            fajl.write("Szép számú asszisztot adtál.\n")
        else:
            fajl.write("Kevés asszisztod volt ebben a karrierben.\n")

        if jatekos["forma"] >= 200:
            fajl.write("Nagyon sokat fejlődtél az edzéseken.\n")
        elif jatekos["forma"] >= 100:
            fajl.write("Sokat fejlődtél az edzéseken.\n")
        elif jatekos["forma"] >= 50:
            fajl.write("Láthatóan fejlődtél a szezonok alatt.\n")
        else:
            fajl.write("Több edzésre és jobb formára lesz szükséged.\n")

        fajl.write("\nSok sikert a következő szezonhoz!\n")


def szezon_lejatszasa(jatekos):
    szezon_nap = szezon_hossz_bekeres()

    print("")
    print(f"-- KEZDŐDHET A(z) {jatekos['szezon']}. SZEZON --")

    for i in range(1, szezon_nap + 1):
        print("")
        print(f"{i}. nap a karrieredben")

        dontesek = random.choice(["edzes", "meccs", "szabadnap"])

        if dontesek == "meccs":
            jatekos["meccs"] += 1
            ellenfelek(jatekos)
            merkozes = game()
            gol_szamlalo(merkozes, jatekos)
            assziszt_szamlalo(merkozes, jatekos)

        elif dontesek == "edzes":
            egy_edzes = edzes(jatekos)
            fejlodes(egy_edzes, jatekos)

        else:
            energiad(jatekos)

    ertek(jatekos)
    szezon_vege()

    print("Itt vannak a statisztikáid:")
    print(jatekos)

    fajlba_iras(jatekos)


nev, csapat = karier_kezdes()
jatekos = jatekos_statisztika(nev, csapat)

uj_szezon = "igen"

while uj_szezon == "igen":
    szezon_lejatszasa(jatekos)

    uj_szezon = input("Szeretnél következő szezont? igen/nem: ").lower()

    if uj_szezon == "igen":
        jatekos["szezon"] += 1
        print("")
        print("Kezdődik a következő szezon!")
    else:
        print("")
        print("Karrier vége.")
        print("A statisztikáid ki lettek írva a Karrier.txt fájlba.")

def tetelek_betoltese(fajlnev):
    tetelek = []

    try:
        with open(fajlnev, mode="r", encoding="utf-8") as fajl:
            sorok = fajl.readlines()
    except FileNotFoundError:
        return tetelek

    # Az első sor (sorok[0]) a fejléc, ezért a második sortól (index 1) indulunk
    for sor in sorok[1:]:
        tisztitott_sor = sor.strip()
        if not tisztitott_sor:
            continue
        reszek = tisztitott_sor.split(";")

        megjegyzes = ""
        if len(reszek) > 5:
            megjegyzes = reszek[5].strip()

        tetel = {
            "id": int(reszek[0].strip()),
            "datum": reszek[1].strip(),
            "tipus": reszek[2].strip(),
            "kategoria": reszek[3].strip(),
            "osszeg": int(reszek[4].strip()),
            "megjegyzes": megjegyzes,
        }
        tetelek.append(tetel)

    return tetelek


def tetelek_mentese(fajlnev, tetelek):
    sorok = ["id;datum;tipus;kategoria;osszeg;megjegyzes\n"]

    for tetel in tetelek:
        sor_reszek = [
            str(tetel["id"]),
            str(tetel["datum"]),
            str(tetel["tipus"]),
            str(tetel["kategoria"]),
            str(tetel["osszeg"]),
            str(tetel.get("megjegyzes", "")),
        ]

        sor_szoveg = ""
        index = 0
        for resz in sor_reszek:
            if index > 0:
                sor_szoveg = sor_szoveg + ";"
            sor_szoveg = sor_szoveg + resz
            index = index + 1

        sor_szoveg = sor_szoveg + "\n"
        sorok.append(sor_szoveg)

    with open(fajlnev, mode="w", encoding="utf-8") as fajl:
        fajl.writelines(sorok)
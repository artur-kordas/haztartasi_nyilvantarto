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

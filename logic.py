BEVETEL_KATEGORIAK = {
    "m": "Munkajövedelem",
    "t": "Tőkejövedelem",
    "i": "Ingatlan jövedelem",
    "e": "Egyéb bevétel",
}

KIADAS_KATEGORIAK = {
    "l": "Lakhatás",
    "é": "Élelmiszer",
    "k": "Közlekedés",
    "e": "Egyéb kiadás",
}


def kovetkezo_id(tetelek):
    """Visszaadja a következő szabad egész azonosítót."""
    max_id = 0
    for tetel in tetelek:
        if tetel["id"] > max_id:
            max_id = tetel["id"]
    return max_id + 1


def tetel_hozzaadasa(tetelek, datum, tipus, kategoria, osszeg, megjegyzes):
    """Új tételt fűz a listához."""
    uj_tetel = {
        "id": kovetkezo_id(tetelek),
        "datum": datum,
        "tipus": tipus,
        "kategoria": kategoria,
        "osszeg": osszeg,
        "megjegyzes": megjegyzes,
    }
    tetelek.append(uj_tetel)

def tetel_keresese_id_alapjan(tetelek, tetel_id):
    """Megkeresi a megadott ID-jú tételt, vagy None-t ad vissza ha nem találja."""
    for tetel in tetelek:
        if tetel["id"] == tetel_id:
            return tetel
    return None

def tetel_modositasa(tetelek, tetel_id, datum, tipus, kategoria, osszeg, megjegyzes):
    """Módosítja a megadott ID-jú tételt."""
    tetel = tetel_keresese_id_alapjan(tetelek, tetel_id)
    if tetel is None:
        return False

    tetel["datum"] = datum
    tetel["tipus"] = tipus
    tetel["kategoria"] = kategoria
    tetel["osszeg"] = osszeg
    tetel["megjegyzes"] = megjegyzes
    return True

def tetel_torlese(tetelek, tetel_id):
    """Törli a megadott ID-jú tételt a listából. Sikeres törléskor True-t ad vissza."""
    for index in range(len(tetelek)):
        tetel = tetelek[index]
        if tetel["id"] == tetel_id:
            del tetelek[index]
            return True
    return False

def legnagyobb_tetel_tipus_alapjan(tetelek, tipus):
    """Megkeresi és visszaadja a megadott típusú ('Bevétel' vagy 'Kiadás') legnagyobb összegű tételt."""
    legnagyobb = None

    for tetel in tetelek:
        if tetel["tipus"] == tipus:
            if legnagyobb is None or tetel["osszeg"] > legnagyobb["osszeg"]:
                legnagyobb = tetel

    return legnagyobb

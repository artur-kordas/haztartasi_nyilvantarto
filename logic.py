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

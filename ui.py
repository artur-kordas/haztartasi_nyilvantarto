from datetime import date

from logic import (
    BEVETEL_KATEGORIAK,
    KIADAS_KATEGORIAK,
    legnagyobb_tetel_tipus_alapjan,
    tetel_hozzaadasa,
    tetel_keresese_id_alapjan,
    tetel_modositasa,
    tetel_torlese,
)

from storage import tetelek_mentese
from storage import tetelek_betoltese

FAJLNEV = "tetelek.csv"


def fo_menu(tetelek, fajlnev):
    while True:
        print("\n=== HÁZTARTÁSI KÖLTSÉG- ÉS BEVÉTELNYILVÁNTARTÓ ===")
        print("1. Új tétel rögzítése")
        print("2. Tétel módosítása")
        print("3. Tétel törlése")
        print("4. Összes tétel listázása")
        print("5. Legnagyobb bevételű tétel")
        print("6. Legnagyobb kiadású tétel")
        print("7. Kilépés")

        valasztas = input("Válassz menüpontot (1-7): ").strip()

        if valasztas == "1":
            _uj_tetel_menu(tetelek, fajlnev)
        elif valasztas == "2":
            _modositas_menu(tetelek, fajlnev)
        elif valasztas == "3":
            _torles_menu(tetelek, fajlnev)
        elif valasztas == "4":
            _tetelek_kiirasa(tetelek)
        elif valasztas == "5":
            _legnagyobb_tetel_menu(tetelek, "Bevétel")
        elif valasztas == "6":
            _legnagyobb_tetel_menu(tetelek, "Kiadás")
        elif valasztas == "7":
            print("Viszlát!")
            break
        else:
            print("Érvénytelen menüpont! Válassz 1 és 7 közötti számot.")


def _uj_tetel_menu(tetelek, fajlnev):
    print("\n--- Új tétel rögzítése ---")
    datum = _beker_datum()
    tipus = _beker_tipus()
    kategoria = _beker_kategoria(tipus)
    osszeg = _beker_osszeg()
    megjegyzes = input("Megjegyzés (elhagyható): ").strip()

    tetel_hozzaadasa(tetelek, datum, tipus, kategoria, osszeg, megjegyzes)
    tetelek_mentese(fajlnev, tetelek)
    print("A tétel rögzítve és automatikusan elmentve!")


def _beker_datum(alapertelmezett=None):
    if alapertelmezett is None:
        alapertelmezett = date.today().strftime("%Y-%m-%d")

    while True:
        datum = input(f"Dátum: (ÉÉÉÉ-HH-NN) [{alapertelmezett}]: ").strip()
        if datum == "":
            return alapertelmezett

        if len(datum) == 10 and datum[4] == "-" and datum[7] == "-":
            ev = datum[0:4]
            ho = datum[5:7]
            nap = datum[8:10]
            if ev.isdigit() and ho.isdigit() and nap.isdigit():
                if 1 <= int(ho) <= 12 and 1 <= int(nap) <= 31:
                    return datum
        print("Hibás dátumformátum! Használd az ÉÉÉÉ-HH-NN formátumot!")


def _beker_tipus(alapertelmezett=None):
    while True:
        if alapertelmezett:
            valasz = input(f"Típus: (b)evétel vagy (k)iadás [{alapertelmezett}]: ").strip().lower()
            if valasz == "":
                return alapertelmezett
        else:
            valasz = input("Típus: (b)evétel vagy (k)iadás: ").strip().lower()

        if valasz == "b":
            return "Bevétel"
        if valasz == "k":
            return "Kiadás"

        print("Hibás típus! Csak a megadott kezdőbetűt írd be!")


def _beker_kategoria(tipus, alapertelmezett=None):
    if tipus == "Bevétel":
        lehetosegek = BEVETEL_KATEGORIAK
    else:
        lehetosegek = KIADAS_KATEGORIAK

    ajanlat_lista = []
    for betu, nev in lehetosegek.items():
        ajanlat_lista.append(f"({betu}){nev[1:]}")

    ajanlat_szoveg = ""
    index = 0
    for elem in ajanlat_lista:
        if index > 0:
            ajanlat_szoveg = ajanlat_szoveg + ", "
        ajanlat_szoveg = ajanlat_szoveg + elem
        index = index + 1

    while True:
        print("Ajánlott kategóriák:", ajanlat_szoveg)

        if alapertelmezett:
            kat = input(f"Kategória [{alapertelmezett}]: ").strip().lower()
            if kat == "":
                return alapertelmezett
        else:
            kat = input("Kategória: ").strip().lower()

        if kat in lehetosegek:
            return lehetosegek[kat]

        print("Hibás kategória! Csak a megadott kezdőbetűt írd be!")



def _beker_osszeg(alapertelmezett=None):
    while True:
        if alapertelmezett is not None:
            szoveg = input(f"Összeg (pozitív egész szám) [{alapertelmezett}]: ").strip()
            if szoveg == "":
                return alapertelmezett
        else:
            szoveg = input("Összeg (pozitív egész szám): ").strip()

        try:
            ertek = int(szoveg)
            if ertek > 0:
                return ertek
            print("Az összegnek 0-nál nagyobbnak kell lennie!")
        except ValueError:
            print("Érvénytelen számformátum! Pozitív egész számot adj meg!")

def _beker_egesz_id(uzenet):
    while True:
        szoveg = input(uzenet).strip()
        try:
            return int(szoveg)
        except ValueError:
            print("Kérlek, érvényes egész számot adj meg!")



def _tetelek_kiirasa(tetelek):
    if not tetelek:
        print("\nNincs megjeleníthető tétel.")
        return

    print("\n--- Tételek ---")
    for tetel in tetelek:
        if tetel["megjegyzes"] != "":
            megj = f" | {tetel['megjegyzes']}"
        else:
            megj = ""

        print(
            f"#{tetel['id']} | {tetel['datum']} | {tetel['tipus']:7s} | "
            f"{tetel['kategoria']} | {tetel['osszeg']} Ft{megj}"
        )


def _modositas_menu(tetelek, fajlnev):
    print("\n--- Tétel módosítása ---")
    tetel_id = _beker_egesz_id("Módosítandó tétel ID-ja: ")
    meglevo = tetel_keresese_id_alapjan(tetelek, tetel_id)

    if meglevo is None:
        print("Nincs ilyen azonosítójú tétel.")
        return

    print("Nyomj Entert, ha az adott mezőt változatlanul hagyod.")
    datum = _beker_datum(meglevo["datum"])
    tipus = _beker_tipus(meglevo["tipus"])
    kategoria = _beker_kategoria(tipus, meglevo["kategoria"])
    osszeg = _beker_osszeg(meglevo["osszeg"])
    megj = input(f"Megjegyzés [{meglevo['megjegyzes']}]: ").strip()
    if megj == "":
        megj = meglevo["megjegyzes"]

    tetel_modositasa(tetelek, tetel_id, datum, tipus, kategoria, osszeg, megj)
    tetelek_mentese(fajlnev, tetelek)
    print("A tétel frissítve és automatikusan elmentve!")

def _torles_menu(tetelek, fajlnev):
    print("\n--- Tétel törlése ---")
    tetel_id = _beker_egesz_id("Törlendő tétel ID-ja: ")
    sikeres = tetel_torlese(tetelek, tetel_id)

    if sikeres:
        tetelek_mentese(fajlnev, tetelek)
        print("A tétel törölve és a fájl automatikusan frissítve.")
    else:
        print("Nincs ilyen azonosítójú tétel.")


def _legnagyobb_tetel_menu(tetelek, tipus):
    if tipus == "Bevétel":
        print("\n--- Legnagyobb bevételű tétel ---")
    else:
        print("\n--- Legnagyobb kiadású tétel ---")

    talalat = legnagyobb_tetel_tipus_alapjan(tetelek, tipus)

    if talalat is None:
        print(f"Nincs rögzített {tipus.lower()} típusú tétel.")
        return

    if talalat["megjegyzes"] != "":
        megj = f" | {talalat['megjegyzes']}"
    else:
        megj = ""

    print(
        f"#{talalat['id']} | {talalat['datum']} | {talalat['tipus']} | "
        f"{talalat['kategoria']} | {talalat['osszeg']} Ft{megj}"
    )




# Itt indul a főprogram !!!

tetelek = tetelek_betoltese(FAJLNEV)
fo_menu(tetelek, FAJLNEV)
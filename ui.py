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




# Itt indul a főprogram !!!

tetelek = tetelek_betoltese(FAJLNEV)
fo_menu(tetelek, FAJLNEV)
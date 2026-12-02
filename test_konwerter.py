
from konwerter import dec_na_system


def testy():
    print("Uruchomienie testow...")

    # test 1 - Konwersja na system szesnastkowy i binarny
    liczby = [0, 1, 10, 15, 16, 255, 256, 1000, 50000, 65535]

    for liczba in liczby:
        assert (dec_na_system(liczba, 16) == hex(liczba)[2:].upper()), \
            "Blad konwersji na system szesnastkowy dla liczby {}".format(liczba)

        assert (dec_na_system(liczba, 2) == bin(liczba)[2:]), \
        "Blad konwersji na system binarny dla liczby {}".format(liczba)

    # test 2 - Liczba przekraczajaca maksymalny zakres
    blad_dane = False
    try:
        dec_na_system(9999999, 16)
    except ValueError:
        blad_dane = True

    assert blad_dane, "Test 2 nie powiodl sie - liczba powyzej zakresu"

    # test 3 - Liczba ujemna
    blad_dane = False
    try:
        dec_na_system(-200, 2)
    except ValueError:
        blad_dane = True

    assert blad_dane, "Test 3 nie powiodl sie - liczba ujemna"


    # test 4 - Liczba zmiennoprzecinkowa
    blad_dane = False
    try:
        dec_na_system(10.5, 2)
    except ValueError:
        blad_dane = True

    assert blad_dane, "Test 4 nie powiodl sie - liczba zmiennoprzecinkowa"


    # test 5 - Tekst zamiast liczby
    blad_dane = False
    try:
        dec_na_system("abc", 16)
    except ValueError:
        blad_dane = True

    assert blad_dane, "Test 5 nie powiodl sie - tekst zamiast liczby"


    # test 6 - Wartosc None
    blad_dane = False
    try:
        dec_na_system(None, 2)
    except ValueError:
        blad_dane = True

    assert blad_dane, "Test 6 nie powiodl sie - wartosc None"


    # test 7 - Nieprawidlowa podstawa systemu
    blad_dane = False
    try:
        dec_na_system(100, 8)
    except ValueError:
        blad_dane = True

    assert blad_dane, "Test 7 nie powiodl sie - nieprawidlowa podstawa"

    print("Wszystkie testy zakonczone powodzeniem")
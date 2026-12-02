
try:
    import machine
except ImportError:
    pass

try:
    from test_konwerter import testy
except ImportError:
    def testy():
        print("Pominiecie testow.")

MIN_W, MAX_W = 0, 65535


def wczytaj_liczbe(komunikat, minimum, maksimum):
    """Pyta tak długo, aż użytkownik poda liczbę z zakresu <minimum, maksimum>."""

    while True:
        tekst = input(komunikat).strip()

        # Sprawdzenie, czy podana wartosc jest liczba
        try:
            wartosc = float(tekst)
        except ValueError:
            print("Blad: Podana wartosc nie jest liczba.")
            continue

        # Sprawdzenie, czy liczba jest calkowita
        if not wartosc.is_integer():
            print("Blad: Podana liczba nie jest calkowita.")
            continue

        wartosc = int(wartosc)

        # Sprawdzenie, czy liczba nie jest ujemna
        if wartosc < 0:
            print("Blad: Podana liczba jest ujemna.")
            continue

        # Sprawdzenie, czy liczba miesci sie w przedziale
        if minimum <= wartosc <= maksimum:
            return wartosc

        print("Blad: dozwolony zakres to {}-{}.".format(minimum, maksimum))


def wczytaj_wybor(komunikat, dozwolone):
    """Zwraca jedną z dozwolonych opcji."""
    while True:
        wybor = input(komunikat).strip().upper()

        if wybor in dozwolone:
            return wybor

        print("Blad: wybierz jedna z opcji: {}".format(", ".join(dozwolone)))



def dec_na_system(liczba, podstawa):
    if type(liczba) != int or liczba < MIN_W or liczba > MAX_W:
        raise ValueError("Nieprawidlowa liczba")

    if type(podstawa) != int or podstawa not in (2, 16):
        raise ValueError("Nieprawidlowa podstawa systemu")

    cyfry = "0123456789ABCDEF"
    wynik = ""

    if liczba == 0:
        return "0"

    while liczba > 0:
        reszta = liczba % podstawa
        wynik = cyfry[reszta] + wynik
        liczba = liczba // podstawa

    return wynik

def formatuj_binarny(wynik):
    """Uzupelnia wynik zerami i grupuje bity po cztery."""

    wynik = wynik.zfill((len(wynik) + 3) // 4 * 4)

    grupy = []

    for i in range(0, len(wynik), 4):
        grupy.append(wynik[i:i + 4])

    return " ".join(grupy)

def main():
    testy()
    print("=== Konwerter systemow liczbowych ===")

    liczba = wczytaj_liczbe("Podaj liczbe dziesietna ({}-{}): ".format(MIN_W, MAX_W), MIN_W, MAX_W)

    cel = wczytaj_wybor("Na jaki system? [B] binarny, [H] szesnastkowy: ", ["B", "H"])

    while True:
        if cel == "B":
            system = 2
            nazwa = "BIN"
        else:
            system = 16
            nazwa = "HEX"

        wynik = dec_na_system(liczba, system)

        if system == 2:
            wynik = formatuj_binarny(wynik)

        print("{} (DEC) = {} ({})".format(liczba, wynik, nazwa))

        dalej = wczytaj_wybor("[D] drugi system, [N] nowa liczba, [K] koniec: ",["D", "N", "K"])

        if dalej == "K":
            print("Do widzenia!")
            break

        if dalej == "D":
            if cel == "B":
                cel = "H"
            else:
                cel = "B"

        if dalej == "N":
            liczba = wczytaj_liczbe("Podaj nowa liczbe dziesietna: ", MIN_W, MAX_W)

            cel = wczytaj_wybor("Na jaki system? [B] binarny, [H] szesnastkowy: ", ["B", "H"])



if __name__ == "__main__":
    main()

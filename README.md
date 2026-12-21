# Drukowanie etykiet Zebra

Program generuje etykietę ZPL i wysyła ją do drukarki skonfigurowanej w CUPS.
Domyślny format to **100 × 50 mm**; rozmiar można zmienić bez edycji kodu.

## Uruchomienie

Otwórz Terminal i przejdź do katalogu projektu:

```bash
cd "/Volumes/python/ProjektyPython/PythonProjectZbraPrinter"
python3 main.py --help
```

Przykładowy wydruk:

```bash
python3 main.py --size 100x50 --title "Produkt" --code "ABC123"
```

Polecenie wysyła zadanie do drukarki. Wymiary podawaj w milimetrach jako
`szerokość x wysokość`, np. `58x40`. Zobacz dostępne opcje przez
`python3 main.py --help`. Można też uruchomić program poleceniem
`python3 print_on_zebra.py`.

## Konfiguracja drukarki

Wyświetl drukarki skonfigurowane w CUPS:

```bash
lpstat -p -d
```

W razie potrzeby podaj nazwę drukarki przy uruchomieniu:

```bash
python3 main.py --printer "Nazwa_z_lpstat" --size 100x50 --title "Produkt" --code "ABC123"
```

Domyślna nazwa jest ustawiona jako `DEFAULT_PRINTER` w `main.py`
(`Zebra_Technologies_ZTC_GK420d`). Można ją nadpisać zmienną środowiskową
`ZEBRA_PRINTER`. Rozmiar etykiety, tekst i generowanie ZPL są obsługiwane
w `label.py`; wysyłka do CUPS znajduje się w `printer.py`.

# smallcupgames.com

Strona studia Small Cup Games. Zwykłe pliki HTML hostowane przez GitHub Pages (gałąź `main`, katalog główny), domena w OVH.

## Jak zmienić teksty

1. Wszystkie teksty we wszystkich językach są w `narzedzia/teksty.py`.
2. Po zmianie uruchom `python3 narzedzia/buduj.py`: wpisze angielski do HTML i zbuduje `assets/i18n.js` z pozostałymi językami.
3. Zrób commit i wyślij na `main`. Strona odświeży się w ciągu minuty lub dwóch.

Języki: angielski (domyślny), polski, niemiecki, hiszpański, francuski, chiński (uproszczony), tajski, japoński. Język wybiera się sam według ustawień przeglądarki; można go zmienić w nagłówku.

## Kolejna gra

Nowa karta w sekcji „Gry” w `index.html` (zamiast karty „Kolejna gra się parzy”) i nowy folder, np. `nazwa-gry/`, wzorowany na `gulpy/`.

## Zasady

- Ścieżki do plików zawsze względne (`assets/...`, `../assets/...`), żeby strona działała pod każdym adresem. Wyjątek: `404.html`.
- Bez zewnętrznych czcionek, skryptów i liczników, więc nie trzeba okienka zgody na ciasteczka.
- Polityka prywatności Gulpy: `gulpy/prywatnosc.html`. Ten sam adres jest wpisany w Google Play.

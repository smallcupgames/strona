# smallcupgames.com

Strona studia Small Cup Games. Zwykłe pliki HTML hostowane przez GitHub Pages (gałąź `main`, katalog główny), domena w OVH.

## Jak zmienić teksty

1. Wszystkie teksty we wszystkich językach są w `narzedzia/teksty.py`.
2. Po zmianie uruchom `python3 narzedzia/buduj.py`: wpisze angielski do HTML i zbuduje `assets/i18n.js` z pozostałymi językami.
3. Zrób commit i wyślij na `main`. Strona odświeży się w ciągu minuty lub dwóch.

Języki: angielski (domyślny), polski, niemiecki, hiszpański, francuski, chiński (uproszczony), tajski, japoński. Język wybiera się sam według ustawień przeglądarki; można go zmienić w nagłówku.

## Kolejna gra

Nowa karta w sekcji „Gry” w `index.html` (zamiast zapowiedzi „Kolejna gra: Trimmy”) i nowy folder, np. `nazwa-gry/`, wzorowany na `gulpy/`.

## Zasady

- Ścieżki do plików zawsze względne (`assets/...`, `../assets/...`), żeby strona działała pod każdym adresem. Wyjątek: `404.html`.
- Linki do stron bez `index.html` (`./`, `../`, `gulpy/`), zgodnie z adresami kanonicznymi, żeby Google nie widział duplikatów.
- Bez zewnętrznych czcionek, skryptów i liczników, więc nie trzeba okienka zgody na ciasteczka.
- Polityka prywatności Gulpy: `gulpy/prywatnosc.html`. Ten sam adres jest wpisany w Google Play.

## Logo

- `assets/logo.svg`: logo na stronie, z delikatnie unoszącą się parą.
- `logo/logo.svg`: to samo logo bez animacji, do druku i innych zastosowań.
- `logo/logo-512.png`, `logo-256.png`, `logo-128.png`, `logo-64.png`: przezroczyste tło, do ciemnych teł.
- `logo/logo-tlo-512.png`: logo na ciemnym, zaokrąglonym kwadracie, do jasnych teł i jako awatar.
- `logo/logo-z-nazwa-jasne-tlo.png` i `logo-z-nazwa-ciemne-tlo.png`: logo z napisem, np. do stopki maila.

Kubek ze spodkiem i przyciskami jak na padzie: krzyżak i 4 kolorowe przyciski. Wybór Jana z 21.12.2026.

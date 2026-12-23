# NUMFECT × RAVEXIS

[English](README.md) · **Polski** · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

![NUMFECT / RAVEXIS — badania i symulacje](research-20261223-cover.svg)

**Brak pozycji to też pozycja.**

NUMFECT to rozwijane środowisko badawcze do rejestrowania danych rynkowych, testowania decyzji i rozliczania symulacji. RAVEXIS to warstwa badawcza projektowana do uczenia się z historii i nowych obserwacji. Nie oferujemy sygnałów inwestycyjnych, nie prowadzimy tu rzeczywistego handlu i nie obiecujemy zysków.

[**Raport badań i testów · 23 grudnia 2026**](REPORT-2026-12-23.pl.md) · [Galeria wykresów](CHARTS.pl.md) · [Dane liczbowe raportu](research-evidence-20261223.json) · [Archiwalny przewodnik](https://github.com/numfect/research-notes/blob/847c054376a5d981a124ea3b4c9232e2e9bf639c/README.pl.md)

## 01 / Dane: budujemy bibliotekę rynku

![Postęp kolekcji: 2 045 973 świec, 2206 z 4446 bloków](research-20261223-collection-pl.svg)

*Migawka z 23.12, 16:51 CET. 49,6% dotyczy obsłużonych bloków, a nie procentu wszystkich możliwych świec. Zbieranie nieukończone.*

Pierwszy etap obejmuje 494 aktywne pary Spot i roczne okna godzinowe. W następnych etapach planowane są dane Futures, inne giełdy i dłuższa historia. Brak danych, różne czasy notowań i zakresy muszą pozostać widoczne w raportach.

## 02 / Dowody: co rzeczywiście przetestowaliśmy

![427/427 wybranych testów offline, 46/46 godzin terminowo, 18/18 decyzji PAPER rozliczonych, 0 zleceń](research-20261223-evidence-pl.svg)

| Próba | Wynik | Co potwierdza |
|---|---:|---|
| Wybrane testy offline LAB, 23.12 | 427/427 | Autorska ponowna regresja, w tym walidacja okien, dziennik i rozliczanie. |
| Kontrolowana próba zbierania danych 1h | 46/46 godzin | Wszystkie kwalifikowane godziny terminowo, p95 15,2 s; kopia odtworzona. |
| Oddzielny BTC PAPER | 18/18 rozliczeń | 161 świec w raporcie i zero oczekujących. |
| Zlecenia giełdowe w tych próbach | 0 | Tryb badawczy, bez rzeczywistych zleceń. |

Są to oddzielne pomiary, nie jeden wspólny test ani certyfikat. Niezależny odbiór techniczny i kwalifikacja przewagi pozostają otwarte.

## 03 / Wynik badań: liczą się koszty, także porażki

![Symulowane wyniki BTC 2026 po kosztach: +1,84/+0,34 PLN i -2,63/-4,53 PLN, WAIT 0](research-20261223-replay-pl.svg)

Na 7 944 godzinach historycznych obserwacji BTC w 2026 r. jeden wariant cenowy uzyskał +1,84 PLN przy bazowym modelu kosztów, ale po zaostrzeniu kosztów tylko +0,34 PLN. Wariant cena + kalendarz był ujemny. WAIT = 0 PLN.

To suma fikcyjnych pozycji o równym nominale 50 PLN, bez dźwigni i kapitalizacji; nie jest to wynik portfela, konta ani rzeczywistych transakcji. **Przewaga niepotwierdzona.** Dane służyły pracom rozwojowym i nie stanowią ostatecznego niezależnego sprawdzianu.

## 04 / Dokąd zmierzamy

![Plan horyzontów RAVEXIS od sekund do miesięcy](research-20261223-horizons-pl.svg)

1. **Dane:** rozszerzanie zweryfikowanej historii Spot → Futures → kolejne giełdy; porównywalny czas, instrumenty, koszty i kompletność.
2. **Badania wielorynkowe:** relacje między krypto, walutami, indeksami oraz wybranymi wskaźnikami makro. Poszukiwanie powtarzalnych anomalii, a nie zakładanie przewagi.
3. **RAVEXIS / ASSET:** odrębne hipotezy krótkiego i długiego horyzontu, z momentem ważności i późniejszym rozliczeniem; uczenie na zweryfikowanych porcjach i niezależna kwalifikacja.
4. **Jakość:** podział chronologiczny, koszty, stres, porównanie do WAIT, kontrola danych przyszłych. Brak wdrożenia i handlu na żywo przed odrębnymi etapami odbioru.

*To plan badań, nie lista wdrożonych funkcji. Aktualnie kolekcja danych nie oznacza samodzielnego, potwierdzonego treningu ani rentowności.*

## 05 / Czytaj więcej

- [Raport techniczny – źródła, ograniczenia i dane testów](REPORT-2026-12-23.pl.md)
- [Galeria aktualnych i edukacyjnych wykresów](CHARTS.pl.md)
- [Przewodnik badawczy z 19.12 – zachowany w historii](https://github.com/numfect/research-notes/blob/847c054376a5d981a124ea3b4c9232e2e9bf639c/README.pl.md)
- [NUMFECT na X](https://x.com/NUMFECT)

Repozytorium dokumentacyjne. Kod silnika, parametry decyzyjne, ustawienia kont, dane dostępowe i prywatne pliki nie są publikowane. Informacja edukacyjna, nie rekomendacja inwestycyjna.

# Wykresy techniczne · NR-2026-12-23, rewizja 2.0

[Strona główna](README.pl.md) · [English](CHARTS.md) · [Metoda i wyniki liczbowe](REPORT-2026-12-23.pl.md) · [Dane źródłowe raportu](research-evidence-20261223.json)

| Wykres | Pytanie badawcze | Rodzaj dowodu |
|---|---|---|
| F01 | Ile historii obsłużono w konkretnych chwilach? | Pomiary liczników |
| F02 | Czy zmierzony p95 spełnia limit próby? | Próba kontrolowana |
| F03 | Jak założone koszty zmieniają wynik netto? | Hipotetyczne odtworzenie historii |
| F04 | Co wyszło w dwóch rozłącznych zbiorach rozwojowych 2 h? | Hipotetyczne odtworzenie historii |

## F01 — kolekcja
![F01](analysis-20261223-collection-pl.png)

Punkty są migawkami z zapisanych czasów; linie łączą obserwacje, nie oznaczają ciągłego pomiaru. Dolna oś przedstawia bloki, nie świece.

## F02 — opóźnienie kolekcji
![F02](analysis-20261223-latency-pl.png)

Zmierzony percentyl porównano z limitem protokołu. Nie publikujemy surowego rozkładu czasów.

## F03 — koszty
![F03](analysis-20261223-cost-pl.png)

Suma hipotetycznych wyników przy stałym nominale, bez kapitalizacji. Dane wykorzystane rozwojowo, nie niezależny końcowy sprawdzian.

## F04 — odtworzenia 2 h
![F04](analysis-20261223-context-pl.png)

Dwa oddzielne zbiory oceny. Liczby w nawiasach oznaczają hipotetyczne wejścia, nie niezależne transakcje. Przewaga niepotwierdzona.

[Archiwalne wykresy edukacyjne (dane fikcyjne)](https://github.com/numfect/research-notes/blob/847c054376a5d981a124ea3b4c9232e2e9bf639c/CHARTS.pl.md)

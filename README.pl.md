# NUMFECT / RAVEXIS — raport inżyniersko-badawczy

[English](README.md) · **Polski** · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**Raport nr NR-2026-12-23 · rewizja 2.0 · status LAB/PAPER · przewaga niepotwierdzona**

[Raport techniczny i metodyka](REPORT-2026-12-23.pl.md) · [Wykresy F01–F04](CHARTS.pl.md) · [Dane zbiorcze](research-evidence-20261223.json) · [Weryfikator publicznych danych](verify_public_report.py)

## 1. Stan dowodów

| ID | Obiekt pomiaru | Wynik | Ocena |
|---|---|---:|---|
| E01 | Zbieranie historii Spot (migawka 16:51:44 CET) | 2 045 973 świec; 2206/4446 bloków | Niezakończone |
| E02 | Kwalifikowane godziny próby zbierania | 46/46, p95 = 15,202 s | PASS w zakresie próby |
| E03 | Integralność i odtworzenie migawki | PASS | Kontrolowany restart serwera: niewykonany |
| E04 | Wybrany zestaw testów LAB | 427/427, ponowienie 30,577 s | Autorski PASS; niezależna weryfikacja oczekuje |
| E05 | Osobny BTC PAPER | 18/18 rozliczonych, 0 zleceń giełdowych | Techniczny pomiar rozliczeń, nie wynik finansowy |
| E06 | Historyczne odtworzenie decyzji | Wyniki dodatnie i ujemne po modelowych kosztach | EDGE NOT CONFIRMED |

Powyższe dowody dotyczą różnego zakresu i czasu. Nie sumujemy ich jako jednego wyniku kwalifikacji systemu.

## 2. F01 — postęp i kompletność danych

![F01: rzeczywisty przebieg i stany bloków](analysis-20261223-collection-pl.png)

**Wniosek:** po wznowieniu liczba zapisanych świec rośnie. 49,62% oznacza obsłużone bloki, w tym 34 częściowe i 82 bez danych; nie oznacza 49,62% pełnego pokrycia historii. 2240 bloków oczekuje.

## 3. F02 — terminowość kontrolowanej próby

![F02: p95 = 15,202 s wobec limitu 60 s](analysis-20261223-latency-pl.png)

**Wniosek:** zmierzony percentyl p95 mieścił się w przyjętym limicie protokołu, 46/46 godzin terminowo. To krótka próba kolekcji; sam wynik nie dowodzi niezawodności długoterminowej ani gotowości do handlu.

## 4. F03 — wrażliwość wyniku na koszty, BTC 2026

![F03: hipotetyczne wyniki przy 0, 10 i 20 pb](analysis-20261223-cost-pl.png)

**Wniosek:** model cenowy uzyskał +1,84 zł przy 10 pb i +0,34 zł przy 20 pb. Wariant z kalendarzem był ujemny już przed kosztami. Wspólny zbiór 7944 obserwacji, odpowiednio 30 i 38 hipotetycznych wejść przy 50 zł nominale. Wykres nie jest wynikiem portfela, a okres był używany rozwojowo. Brak potwierdzonej przewagi.

## 5. F04 — wyniki negatywne, dwa odrębne zbiory

![F04: porównanie wyniku przy dwóch kosztach, dwa oddzielne zbiory](analysis-20261223-context-pl.png)

**Wniosek:** wszystkie pokazane warianty 2 h były ujemne po założonych kosztach. Różne próbki nie są jednym eksperymentem; wynik nie dowodzi, że każdy możliwy model jest nierentowny.

## 6. Następne decyzje badawcze

- **Dane:** ukończenie i audyt bieżącej historii, jawne luki, następnie Futures i porównania między giełdami.
- **Walidacja:** podział chronologiczny, zamrożenie hipotez, test poza próbą, kontrola wielokrotnych porównań, koszty i latencja, benchmark WAIT, ograniczenia kapitału w oddzielnym modelu portfela.
- **Horyzonty:** od sekund do miesięcy, niezależne hipotezy i okresy rozliczeń. Badanie interakcji krypto/Forex/indeksy i zmian strukturalnych jest planem, nie potwierdzonym wynikiem.
- **Bramka:** brak kwalifikacji realnego handlu; niezależne QA i rzeczywista kwalifikacja przewagi wymagane przed promocją modelu.

## 7. Sprawdzalność publicznego raportu

`python verify_public_report.py` uruchamia 9 kontroli spójności opublikowanych agregatów: liczniki, kolejność obserwacji, arytmetykę opłat i wyniki syntetyczne. Sprawdzian nie odtwarza prywatnego silnika ani surowych danych.

[Pełna metodyka, wyniki liczbowe i ograniczenia](REPORT-2026-12-23.pl.md) · [Poprzedni przewodnik badawczy](https://github.com/numfect/research-notes/blob/847c054376a5d981a124ea3b4c9232e2e9bf639c/README.pl.md)

Dokumentacja badawcza, nie rekomendacja inwestycyjna. Prywatne źródła, konfiguracje, logi i dane dostępowe nie są publikowane.

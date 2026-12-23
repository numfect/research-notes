# NUMFECT / RAVEXIS

[English](README.md) · **Polski** · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**NR-2026-12-23 | Rewizja 3.0 | LAB / PAPER | 23.12.2026**

[Wyniki i metodyka](REPORT-2026-12-23.pl.md) · [Wykresy F01–F04](CHARTS.pl.md) · [Dane](research-evidence-20261223.json) · [Weryfikacja](verify_public_report.py)

## 01 — REJESTR POMIARÓW

| ID | Pomiar | Wynik | Status |
|---|---|---:|---|
| E01 | Zapisane świece Spot 1 h, 16:51:44 CET | 2 045 973 | Kolekcja w toku |
| E02 | Obsłużone bloki / plan | 2206 / 4446 (49,62%) | Niepełne pokrycie |
| E03 | Kwalifikowane godziny próby zbierania | 46 / 46 | PASS |
| E04 | Opóźnienie kolekcji p95 / limit | 15,202 / 60 s | PASS |
| E05 | Integrity check / odtworzenie migawki | 2 / 2 | PASS |
| E06 | Wybrane testy offline LAB | 427 / 427 | Autorski PASS; QA niezależne oczekuje |
| E07 | Czas wybranego zestawu testów | 30,577 s | Pomiar LAB |
| E08 | Świece BTC PAPER, 16:07 CET | 161 | Pomiar |
| E09 | Rozliczone decyzje PAPER | 18 / 18 | 0 oczekujących |
| E10 | Zlecenia giełdowe w tych próbach | 0 | PAPER/LAB |
| E11 | Kontrole publicznych agregatów | 9 / 9 | PASS spójności |
| E12 | Kwalifikacja przewagi | NIEPOTWIERDZONA | BLOCK |

## 02 — DANE

| Kategoria | Liczba |
|---|---:|
| Aktywne pary w planie | 494 |
| Pełne bloki | 2090 |
| Częściowe bloki | 34 |
| Bloki bez danych | 82 |
| Oczekujące bloki | 2240 |
| Planowany maksymalny wolumen 365 dni × 24 h × 494 | 4 327 440 świec |

![F01 — pomiary postępu i podział bloków](analysis-20261223-collection-pl.png)

![F02 — p95 względem limitu](analysis-20261223-latency-pl.png)

## 03 — WYNIKI HISTORYCZNE I KOSZTY

BTC Spot, 2026; 7944 obserwacje oceny, horyzont 1 h, nominalnie 50 PLN / wejście, 1×, bez kapitalizacji.

| Wariant | Wejścia | Brutto PLN | Netto 10 pb | Netto 20 pb |
|---|---:|---:|---:|---:|
| Cena | 30 | +3,34 | +1,84 | +0,34 |
| Cena + kalendarz | 38 | −0,73 | −2,63 | −4,53 |
| WAIT | 0 | 0,00 | 0,00 | 0,00 |

![F03 — wynik przy 0, 10 i 20 pb](analysis-20261223-cost-pl.png)

![F04 — wyniki 2 h w osobnych zbiorach 2025 i 2026](analysis-20261223-context-pl.png)

**Wszystkie wyniki pieniężne: hipotetyczne, po modelowych kosztach, nie wynik portfela.** Dane użyte rozwojowo. Bez gwarancji zysku, bez realnych zleceń, bez niezależnej kwalifikacji przewagi.

## 04 — TESTY I OGRANICZENIA

| Kryterium | Wynik |
|---|---|
| Walidacja zakresu świec | PASS w testowanym zakresie |
| Trwały zapis decyzji i rozliczenia | PASS w testowanym zakresie |
| Odrzucenie zakupu ponad dostępną gotówkę w symulacji | PASS |
| Niezależny audyt całego silnika | PENDING |
| Próba kontrolowanego restartu serwera | NOT RUN |
| Pełna historia i kwalifikacja uczenia | PENDING |
| REAL / LIVE | BLOCK |

[Pełny rejestr wyników](REPORT-2026-12-23.pl.md) · [Weryfikator publicznych danych: 9/9](verify_public_report.py)

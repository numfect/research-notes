# NUMFECT | Wykresy i dowody

[English](CHARTS.md) · **Polski** · [Strona projektu](README.pl.md) · [Raport](REPORT-2026-12-23.pl.md)

## Wyniki i plan · 23.12.2026

![Postęp historii](research-20261223-collection-pl.svg)
![Dowody techniczne](research-20261223-evidence-pl.svg)
![Odtworzenie historyczne BTC — wyniki hipotetyczne](research-20261223-replay-pl.svg)
![Plan badań — horyzonty](research-20261223-horizons-pl.svg)

Pierwsze dwa wykresy: pomiary procesu i testów. Trzeci: hipotetyczne wyniki na historycznych danych, nie wynik realny. Czwarty: plan, niewdrożony. [Metoda i ograniczenia](REPORT-2026-12-23.pl.md).

## Przewodnik edukacyjny — sześć fikcyjnych przykładów

Poniższe zachowane ilustracje pokazują, jak czytać testy, nie jak działał rzeczywisty portfel.

## 1. Który rynek ruszył pierwszy?

![Ta sama wiadomość o 09:00. A handluje wcześniej, a pierwsza cena na B pojawia się o 09:10 i wynosi 108. Potem B rośnie do 109.](chart-01-market-timing-pl.png)

A może wyglądać na rynek wyprzedzający tylko dlatego, że B był zamknięty. W tym przykładzie 108 jest pierwszą dostępną ceną B. Dopiero ruch ze 108 do 109 można rozważać jako ruch po otwarciu, jeszcze przed różnicą między ceną kupna i sprzedaży oraz opłatami. To nie dowód, że A przewidział B.

## 2. Strategia kontra gotówka i „kup i trzymaj”

![Od tego samego startu 1 000 zł strategia kończy na 1 018 zł, kup i trzymaj na 1 031 zł, a gotówka na 1 000 zł.](chart-02-benchmarks-pl.png)

Ten sam czas i punkt startu dla trzech wariantów. Dwie ścieżki z inwestycją uwzględniają modelowe koszty. Strategia kończy 18 zł nad gotówką, ale 13 zł poniżej „kup i trzymaj”. Po drodze spadła z 1 024 do 970 zł: 54 zł od szczytu, czyli około 5,3%. Samo saldo końcowe tego nie pokaże. Gotówka jest tu płaskim punktem odniesienia bez odsetek.

## 3. Mapa godzin zysków i strat

![Pięć fikcyjnych sesji i cztery przykładowe pory. Sumy po kosztach to +13, −2, +20 i −4 zł, łącznie +27 zł.](chart-03-time-heatmap-pl.png)

Każde pole to wynik po kosztach w jednej sesji i przedziale czasu. Niebieski oznacza zysk, beżowy stratę, a neutralny szary zero. Najlepiej wypadająca pora w pięciu fikcyjnych sesjach nie dowodzi, że w tych godzinach stale warto handlować. Wykres nie pokazuje realnych pozycji ani godzin działania silnika.

## 4. Jak koszty zmieniają wynik

![48 zł przed kosztami minus 12 zł prowizji i 9 zł spreadu oraz poślizgu daje 27 zł po kosztach.](chart-04-cost-waterfall-pl.png)

To rozliczenie tych samych pięciu fikcyjnych sesji co na mapie godzin. Koszty zabrały 21 zł, czyli około 44% wyniku przed kosztami. Różnicę cen kupna i sprzedaży oraz poślizg liczymy tylko raz: jeśli już są w cenach wykonania, nie odejmujemy ich ponownie.

## 5. Dlaczego nie było transakcji?

![Z 25 fikcyjnych przypadków bez pozycji 12 to decyzje o rezygnacji, 6 to brak danych, 4 to blokady, a 3 to niewykonane zlecenia.](chart-05-no-trade-reasons-pl.png)

Tylko w 12 z 25 przypadków system świadomie odpuścił okazję. Reszta to inny rodzaj informacji: brak wiarygodnych danych, blokada lub brak wykonania po próbie. Blokada może być poprawnym zachowaniem. Same kategorie nie są dowodem błędu ani utraconego zysku.

## 6. Wysoka trafność nie wystarcza

![Osiem wygranych po 1 zł daje +8 zł, dwie straty po 5 zł dają −10 zł. Razem −2 zł przed prowizją.](chart-06-win-rate-pl.png)

Osiem wygranych na dziesięć to 80% trafności. Tutaj przeciętna strata jest pięć razy większa od przeciętnego zysku, więc kończymy na minusie jeszcze przed prowizją. Liczbę wygranych zawsze warto czytać razem z wielkością zysków, strat i kosztów.

[Powrót do przewodnika](README.pl.md) · [Charts in English](CHARTS.md)

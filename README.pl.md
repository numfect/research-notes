# NUMFECT | Co rynek zdążył już wycenić?

[Read in English](README.md) · **Polski** · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**[Galeria: sześć przykładowych wykresów](CHARTS.pl.md)**

Języki dobraliśmy z myślą o szerokim gronie odbiorców, inspirując się G20. Nie jest to oficjalna lista języków G20.

**No position is a position.**  
**Brak pozycji to też pozycja.**

**English summary.** NUMFECT is a prototype for testing decisions without risking real money. This public guide explains what we follow across crypto, FX and less-followed markets, what we count as evidence, and why we compare action with doing nothing. All numerical examples below are fictional. No source code, execution rules or private test results are included.

**Streszczenie po polsku.** NUMFECT to prototyp do testowania decyzji bez ryzykowania prawdziwych pieniędzy. Ten publiczny przewodnik pokazuje, co obserwujemy w krypto, na Forexie i na mniej śledzonych rynkach, co uznajemy za dowód i dlaczego porównujemy działanie z brakiem pozycji. Wszystkie przykłady liczbowe są fikcyjne. Nie ujawniamy kodu, reguł wykonania ani prywatnych wyników.

**Czas lektury: około 30 minut razem z przykładami i krótkimi ćwiczeniami.**
### Spis treści

1. [Co budujemy i gdzie jesteśmy](#chapter-01)
2. [Mapa obserwacji](#chapter-02)
3. [Co było wiadomo w chwili decyzji](#chapter-03)
4. [Czy jeden rynek wyprzedza drugi](#chapter-04)
5. [Co zostaje po kosztach](#chapter-05)
6. [Kiedy brak pozycji ma sens](#chapter-06)
7. [Jak odróżniamy ciekawy wynik od dowodu](#chapter-07)
8. [Trzy publiczne studia przypadku](#chapter-08)
9. [Co zobaczysz w raportach](#chapter-09)
10. [Słownik i źródła](#chapter-10)

<a name="chapter-01"></a>

## 1. Co budujemy i gdzie jesteśmy

![Ilustracja 1: Co budujemy i gdzie jesteśmy](figure-01-prototype.svg)

*Najpierw obserwacja, potem test i wniosek. Te etapy nie są dowodem rentowności.*

Wyobraź sobie, że otwierasz wykres wieczorem. Widać, gdzie cena spadła, gdzie odbiła i gdzie „wystarczyło” kupić. To prawda o wykresie, ale jeszcze nie prawda o decyzji. Rano nie znałeś dalszego ciągu. W chwili, gdy zobaczyłeś zmianę, rynek mógł już uwzględnić większość informacji. Cena na ekranie mogła wyglądać lepiej niż cena, po której dałoby się kupić. A gdybyś wszedł, nie miałbyś pewności, czy warto czekać, czy wyjść.

NUMFECT powstaje po to, żeby móc wrócić właśnie do tego momentu. Chcemy zobaczyć, jakie informacje były wtedy dostępne, jaka decyzja z nich wynikała, co mogło uniemożliwić wykonanie i jaki wynik zostałby po rozliczeniu kosztów. Użytkownik powinien móc zrozumieć różnicę między „system widział możliwość”, „symulator otworzył pozycję” i „na tej pozycji został zysk”. Dziś te trzy zdania zbyt łatwo zlewają się w jedno.

Na razie zaczynamy od krypto i trybu **PAPER**, czyli symulacji na wirtualnych pieniądzach. Prototyp przeszedł kontrolowany cykl zakupu, sprzedaży i rozliczenia prowizji. W osobnej próbie nie otworzył pozycji na rynkach, których ta wersja nie obsługiwała. To dwa różne osiągnięcia techniczne: poprawne rozliczenie i poprawna odmowa. Żadne z nich nie mówi, że strategia jest rentowna. Nie prowadzimy w tym przewodniku handlu na żywo, nie publikujemy sygnałów i nie obiecujemy wyniku.

### Aktualizacja prac · 19 grudnia 2026

- **Jeden budżet dla kilku rynków.** W osobnej symulacji środki zarezerwowane przez jedną operację nie mogły zostać wydane ponownie przez drugą. Raport tylko do odczytu rozdziela wolną gotówkę od rezerw i pokazuje rezerwy według instrumentu.
- **Bez podwójnego rozliczenia po restarcie.** W oddzielnym teście zatrzymaliśmy proces tuż po zapisie. Ponowienie tej samej operacji po wznowieniu nie dopisało drugiego rozliczenia.
- **Cena i koszty w backteście.** Na danych syntetycznych potwierdziliśmy, że decyzja podjęta po zamknięciu świecy została wykonana po cenie otwarcia następnej, a nie po wcześniejszej cenie zamknięcia. W innym teście zakup odrzucono, bo jego całkowity koszt przekraczał dostępną gotówkę.

To wyniki osobnych, kontrolowanych prób. Nie potwierdzają gotowości do handlu na żywo ani rentowności strategii. Następny krok to połączenie rezerwacji środków z otwieraniem pozycji w symulacji.

Docelowy produkt ma pomagać także wtedy, gdy strategia się nie sprawdza. Jeśli odpowiedź brzmi „na tym wykresie było ładnie, ale po kosztach reguła przegrywa”, badanie nie było stratą czasu. Pozwoliło porzucić pomysł bez ryzykowania pieniędzy. To również powód, dla którego nie chcemy mierzyć postępu wyłącznie liczbą nowych wskaźników, automatyzacji czy transakcji.

Rozróżniamy trzy stopnie: **obserwacja** opisuje, co się stało; **test** sprawdza jedno wyjaśnienie; **wniosek** mówi, co test naprawdę rozstrzyga. Ładna opowieść nie zastępuje testu, a poprawny technicznie test nie zastępuje przewagi. Ten dziennik jest o pytaniach i standardzie dowodu. Logika wykonania, parametry i własne materiały badawcze pozostają prywatne.

<a name="chapter-02"></a>

## 2. Mapa obserwacji

![Ilustracja 2: Mapa obserwacji](figure-02-markets.svg)

*Cztery obszary obserwacji. Symbole nie oznaczają pozycji handlowych.*

| Obszar | Co chcemy rozumieć | Jak traktujemy go dziś |
|---|---|---|
| Krypto | Dynamikę ruchów, różnice płynności i to, ile ruchu zostaje po reakcji | Priorytet prototypu PAPER |
| Forex | Wpływ sesji, wspólnych informacji i waluty rozliczenia na porównanie wyników | Kierunek dalszych badań |
| Energia | Wpływ pogody, popytu i ograniczeń podaży na ceny prądu, gazu i ropy | Obserwacja i pytania do testów |
| Emisje, metale, fracht i woda | Co mierzą różne serie i kiedy mogą pomóc zrozumieć otoczenie innego rynku | Obserwacja; nie każdy odczyt jest ceną transakcji |

### Krypto: ten sam wykres nie znaczy ten sam rynek

Gdy duże krypto rusza, wiele innych potrafi zareagować w zbliżonym momencie. Nas interesuje nie to, ile kresek wygląda podobnie, tylko jak odróżnić ruch wspólny od ruchu, który jeden rynek rzeczywiście poprzedził. Małe aktywo może mieć na wykresie większą zmianę procentową, ale mniejszą płynność. Jeśli pojedyncza drobna transakcja odświeżyła ostatni kurs, wykres może sugerować okazję, której większe zlecenie nie byłoby w stanie wykorzystać.

Patrzymy też na to, **w czym jest liczony wynik**. Aktywo może zyskać w złotych, a jednocześnie stracić względem aktywa, za które zostało kupione. Dla człowieka pytającego „ile mam teraz w PLN?” ważna jest polska wycena. Dla badacza pytającego „czy ta zamiana zwiększyła liczbę jednostek waluty wyjściowej?” ważna jest para, na której przeprowadzono próbę. Odpowiedzi mogą być różne i obie poprawne.

### Forex: ruch waluty czy ruch warunków?

Dwie pary mogą zareagować podobnie, bo mają wspólną walutę albo dlatego, że oba rynki dostały tę samą wiadomość makroekonomiczną. Chcemy oddzielić to od sytuacji, w której obserwacja pierwszego rynku pomaga przewidywać późniejszą zmianę na drugim. To wymaga porównania równych okresów, jawnego punktu startu oraz kontroli tego, co było już wiadomo.

Kurs referencyjny jest przydatny do przeliczenia portfela, ale nie jest tym samym co oferta kupna lub sprzedaży dostępna w chwili decyzji. Nie można wyceniać porannego wejścia po później ogłoszonym kursie i udawać, że system znał go wcześniej. W raporcie chcemy pokazywać, kiedy kurs służy wyłącznie celom księgowym, a kiedy odtwarzamy z danych rzeczywisty moment decyzji. NBP opisuje [harmonogram publikacji swoich tabel](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/).

### Energia: w tej cenie jest fizyczny świat

Cena prądu dla jednej doby może zależeć od prognozowanego popytu, dostępnej produkcji, pogody i możliwości przesyłu. To nie jest po prostu kolejna świeca, którą można porównać z wykresem krypto. W danych dnia następnego rozróżniamy dzień dostawy od chwili opublikowania wyniku aukcji. Pytanie „co system mógł wiedzieć przed aukcją?” nie jest pytaniem o to, „jaka pogoda faktycznie wystąpiła”. Więcej o europejskim łączeniu rynków dnia następnego opisuje [ENTSO-E](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/).

W przypadku ropy i gazu rozróżniamy szok informacyjny od potwierdzonego ograniczenia podaży. Da się postawić hipotezę, że kontynuacja jest bardziej prawdopodobna, kiedy problem fizyczny trwa. Da się także wskazać powód, dla którego to nie wystarczy: zanim potwierdzenie będzie publiczne, oczekiwana skala zakłócenia może już znajdować się w cenie. Oba zdania mogą być prawdziwe. Dopiero porównanie podobnych zdarzeń pokaże, czy po potwierdzeniu regularnie zostaje coś do wykorzystania.

### Pozostałe nisze: indeks informuje, ale nie składa zlecenia

Indeks frachtu może mówić o kosztach przewozu w określonym segmencie. Nie oznacza jednej ceny za każdy rodzaj ładunku i trasę. Indeks wody jest obserwacją określonej części rynku, nie uniwersalną ceną wody. Kontrakt na surowiec, indeks i giełdowy produkt dający ekspozycję na ten surowiec mogą mieć różne ceny i różne zachowanie. Różnica nie jest automatycznie błędem źródła. Trzeba ustalić definicję każdego odczytu.

Jeśli jedna seria jest aktualizowana według sesji giełdy, a druga raz na tydzień, wpisanie ostatniego odczytu w puste dni nie tworzy nowych danych. Przy zmianie miesiąca kontraktu trzeba wiedzieć, czy porównujemy ten sam kontrakt, czy serię zestawioną według jawnej reguły. Można wykorzystać takie serie do szukania pytań. Nie można na ich podstawie przedstawiać zysku z pozycji, której nie odtworzono.

### Jak czytać mapę

To mapa kierunku, nie katalog wdrożonych funkcji. Zainteresowanie rynkiem nie znaczy, że istnieje dostęp do danych o wymaganej jakości, że można składać zlecenia ani że znaleziono przewagę. Te trzy kwestie sprawdzamy osobno. Czasem rynek jest interesujący właśnie dlatego, że wyjaśnia ruch gdzie indziej, nawet jeśli nigdy nie będzie przedmiotem symulowanej transakcji.

<a name="chapter-03"></a>

## 3. Co było wiadomo w chwili decyzji

![Ilustracja 3: Co było wiadomo w chwili decyzji](figure-03-clock.svg)

*09:10 to fikcyjne wejście. Wzrost do 108 wydarzył się przed nim.*

Pojedynczy wykres może ukryć kilka zegarów. Pierwszy to czas zdarzenia. Drugi to czas, kiedy wiadomość stała się publiczna. Trzeci to czas, kiedy można było skorzystać z notowania. Jeśli źródło publikuje z opóźnieniem albo zmienia dane po pierwszym odczycie, dochodzi jeszcze różnica między wersją dostępną wtedy i wersją widoczną później.

**Fikcyjny przykład:** rynek A zaczyna rosnąć o 09:00. Publiczna wiadomość pojawia się o 09:04. Pierwsze kwotowanie rynku B, z którego można byłoby skorzystać, pojawia się o 09:10. Do tego czasu B urósł już ze 100 do 108; o 09:30 jest na 109. Jeżeli badamy decyzję po wiadomości, ruch ze 100 do 108 nie jest naszym wynikiem. Od dostępnego punktu wejścia cena rośnie tylko o 1, czyli około 0,93% przed kosztami. Jeśli dostępne zlecenie kupna jest jeszcze droższe, pozostaje mniej.

To nie oznacza, że ruch A był nieistotny. Może być użyteczny dla kogoś, kto miał inną regułę, szybsze źródło albo inny instrument. Oznacza jedynie, że nie wolno pożyczać mu lepszego wejścia z przeszłości i przepisywać wyniku na konto późniejszej decyzji.

Własną pułapkę ma każda świeca. Znając maksimum i minimum tej samej świecy, niekoniecznie wiemy, które wystąpiło pierwsze. Gdy oba poziomy mogły spowodować przeciwne rozstrzygnięcia, nie wybieramy bez uzasadnienia korzystniejszego. Lepsze dane mogą to rozstrzygnąć. Jeżeli ich nie ma, uczciwa odpowiedź to przedział wyników albo pozycja oznaczona jako nierozstrzygnięta.

**Ćwiczenie:** B miał ostatni kurs 108, ale pierwsza dostępna oferta sprzedaży do kupna opiewała na 108,50. O 09:30 można wyjść po 108,70, a nie po 109. Co zostało? 0,20 na jednostkę przed prowizją, nie 1,00. A jeśli prowizja obu stron wynosi łącznie 0,25 na jednostkę, pozycja przechodzi na minus. To różnica między wykresem a wykonalnym wynikiem.

Inny przykład to pogoda. Jeżeli oceniamy decyzję przed aukcją energii, porównujemy prognozę znaną wtedy z późniejszą ceną. Nie podmieniamy prognozy zmierzoną produkcją ani poprawioną prognozą z kolejnego dnia. Dane o tym, co faktycznie nastąpiło, są potrzebne do wyjaśnienia wyniku. Nie wolno ich cofać w czasie i przedstawiać jako wcześniejszej wiedzy.

<a name="chapter-04"></a>

## 4. Czy jeden rynek wyprzedza drugi

![Ilustracja 4: Czy jeden rynek wyprzedza drugi](figure-04-lead-lag.svg)

*① Wspólna przyczyna. ② A wyprzedza B: osobna hipoteza, która wymaga dowodu.*

Podobny kierunek ruchu nie dowodzi, że rynek A steruje rynkiem B. Dwie wartości mogą rosnąć razem, bo mają wspólną przyczynę: zmianę oczekiwań, skok awersji do ryzyka albo jedną ważną publikację. Mogą też reagować w podobnym kierunku tylko w wybranym okresie. Zależność może odwrócić się, gdy zmieni się płynność lub inna informacja stanie się ważniejsza.

Przez **wyprzedzenie** rozumiemy w tym przewodniku praktyczne pytanie: czy po obserwacji A można rozpoznać zmianę B, która jeszcze nie nastąpiła i jest dostępna po realistycznej cenie? Sam fakt, że dane z A mają wcześniejszą godzinę, jest za słaby. Jeżeli jeden rynek działa w weekend, a drugi otwiera się w poniedziałek, pierwszeństwo może wynikać wyłącznie z kalendarza.

Chcemy też rozróżnić kierunek i proporcję. Taka obserwacja jak „A rósł o 1%, a B o 2%” nie ustanawia współczynnika dwa do jednego. Trzeba zobaczyć, czy relacja powtarza się przy innych zakresach ruchu, przy spadkach, w spokojnych sesjach i po różnych informacjach. Jeżeli zależność występuje tylko w jednym typie sytuacji, to nadal może być ciekawy wynik. Nie można go jednak opisywać jako uniwersalnej reguły.

Do porównania przydaje się prosty punkt odniesienia: zamiast korzystać z A, sprawdzamy, ile da się wywnioskować z samego B. Gdy oba warianty wypadają podobnie, dodatkowa informacja może brzmieć imponująco, ale praktycznie nic nie wnosić. Jeżeli po uwzględnieniu opóźnienia i kosztów różnicy już nie ma, to właśnie jest odpowiedź na pytanie o użyteczność.

**Ćwiczenie:** Masz sześć zdarzeń, przy których A zareagował wcześniej. W czterech oba rynki dostały wspólną wiadomość w chwili, gdy B nie handlował. W dwóch pozostałych B był już otwarty. Które przypadki lepiej badają wyprzedzenie? Te dwa są lepszym punktem startu, ale jest ich zbyt mało na mocne twierdzenie. Pozostałe cztery mogą być świetnymi przykładami wpływu różnego kalendarza. Nie trzeba ich wyrzucać; trzeba nadać im właściwą rolę.

Wspólna metoda może przejść z krypto na Forex i energię: pilnuj zegara, porównaj z prostą alternatywą, policz koszty, szukaj przykładu, który przeczy tezie. Nie zakładamy, że razem z metodą przeniosą się konkretne reguły. Przewaga w jednym miejscu nie daje licencji na stosowanie tej samej decyzji wszędzie.

<a name="chapter-05"></a>

## 5. Co zostaje po kosztach

![Ilustracja 5: Co zostaje po kosztach](figure-05-after-costs.svg)

*Ruch z wykresu → różnica wykonalnych cen → wynik po prowizji. Dane fikcyjne.*

Na wykresie najbardziej widoczna jest zmiana ceny, ale wynik zależy także od różnicy między ceną kupna i sprzedaży, opłat i wielkości zlecenia. **Spread** to różnica między najbliższą ofertą kupna a najbliższą ofertą sprzedaży. **Poślizg** to różnica między oczekiwaną ceną wykonania a ceną, którą da się uzyskać w danych warunkach. **Płynność** mówi nie tylko o tym, czy ktokolwiek handluje, lecz także ile można kupić lub sprzedać bez istotnej zmiany ceny.

**Fikcyjny przykład w PLN:** wykres sugeruje zakup za 100 zł i sprzedaż za 102 zł. Dane o wykonalnych ofertach pokazują zakup po 100,60 zł i sprzedaż po 101,40 zł. Z dwóch złotych robi się 80 groszy. Gdy łączna prowizja to 90 groszy, wynik wynosi **−0,10 zł**, choć cena na wykresie urosła. W tym przykładzie różnicę między cenami z wykresu a ofertami uwzględniliśmy już w cenach wykonania. Nie odejmujemy jej ponownie jako osobnego kosztu.

| Co liczymy | Fikcyjna wartość | Co mówi liczba |
|---|---:|---|
| Różnica cen na wykresie | +2,00 zł | Zmiana referencyjna, nie wynik transakcji |
| Różnica między wykonalną sprzedażą i zakupem | +0,80 zł | Wynik przed prowizją |
| Prowizja łącznie | −0,90 zł | Koszt obu stron transakcji |
| Wynik po opłatach | **−0,10 zł** | Co zostało w modelu po rozliczeniu |

Są też koszty, których w prostym przykładzie nie widać. Jeśli trzymamy instrument wymagający finansowania, jego koszt może zależeć od czasu. Jeśli zmieniamy miesiąc kontraktu, trzeba odróżnić ruch rynku od efektu przejścia między seriami. Jeżeli wycena jest w PLN, a handel odbywa się w innej walucie, wynik samej pozycji różni się od zmiany wartości po przeliczeniu. Każdy z tych elementów powinien być widoczny jako osobna pozycja, o ile dotyczy testu.

Bardzo ważne jest porównywanie tej samej skali. Zysk z pojedynczej transakcji nie równoważy straty w całym portfelu. Dodatkowo ta sama prowizja kwotowa może być mała przy dużym zakupie, a znacząca przy małym. Z kolei przy dużym zleceniu może pogorszyć się cena wykonania. „Większa pozycja daje ten sam procent” i „ta sama liczba transakcji daje proporcjonalny zysk” to założenia, nie dane.

Prowizję można odjąć w modelu do grosza. Największa niewiadoma może jednak dotyczyć samego wejścia: czy wybrana ilość była po danej cenie możliwa do zrealizowania? Jeśli znamy wyłącznie ostatnią cenę, powinniśmy pokazać wrażliwość na mniej korzystne wykonanie albo uznać, że nie mamy danych do rozstrzygnięcia. Nie warto robić kalkulacji z przesadną precyzją tam, gdzie punkt wyjścia jest umowny.

**Ćwiczenie:** strategia wygrywa 8 razy po 1 zł i przegrywa 2 razy po 5 zł. Czy 80% trafności daje zysk? Nie: 8 zł zysków minus 10 zł strat to **−2 zł**, jeszcze przed prowizjami. W raporcie obok trafności potrzebujemy wielkości wygranych i przegranych oraz tego, jak duże spadki po drodze trzeba było przetrwać.

<a name="chapter-06"></a>

## 6. Kiedy brak pozycji ma sens

![Ilustracja 6: Kiedy brak pozycji ma sens](figure-06-no-trade.svg)

*Cztery możliwości: świadoma rezygnacja, brak danych, blokada lub brak wykonania.*

Brak pozycji jest wynikiem, ale nie każdy brak pozycji znaczy to samo. Jeśli system miał poprawne dane i warunki nie dały podstawy do wejścia, to decyzja o powstrzymaniu się. Jeśli nie było aktualnego odczytu, to brak danych. Jeśli rynek był nieobsługiwany lub zawiodła kontrola zapisu, to blokada techniczna. Dla portfela wszystkie trzy przypadki mogą chwilowo wyglądać identycznie. Dla nauki są zupełnie różne.

| Co się stało | Jak czytać brak transakcji |
|---|---|
| Są informacje, ale nie uzasadniają wejścia | Świadoma decyzja: brak pozycji |
| Nie ma aktualnego kwotowania lub brakuje istotnych informacji | Nie oceniono okazji; brak danych |
| Instrument nieobsługiwany albo operacja nie przeszła kontroli | Blokada techniczna; to nie sygnał rynkowy |
| Próba otwarcia nie została wykonana po dostępnej cenie | Brak wykonania; nie udajemy transakcji |

Kiedy oceniamy regułę pomijania wejść, nie patrzymy tylko na uniknięte straty. Trzeba policzyć również pominięte zyski. Jeśli reguła usunęła jedną stratę o wartości 8 zł, ale usunęła też trzy zyski po 4 zł, upraszczając, pogorszyła wynik o 4 zł. To nie oznacza jeszcze, że reguła jest bezwartościowa: może zmniejszać ryzyko w wyjątkowo trudnych warunkach. Taki efekt trzeba jednak nazwać, zamiast przedstawiać go jako poprawę zysku.

Przydatne są trzy osobne porównania: gotówka, wariant bez danego dodatkowego warunku i prosty wariant odniesienia dla tego samego rynku. Gotówka mówi, czy działanie w ogóle coś wniosło. Wariant bez warunku pomaga ocenić, czy nowy filtr poprawił proces. Prosty wariant pokazuje, czy złożoność ma wartość ponad banalną alternatywę. Wszystkie porównania potrzebują tych samych okien, porównywalnego ryzyka i spójnego traktowania kosztów.

Po otwarciu pozycji pytanie się zmienia. Na wejściu pytamy, czy istnieje uzasadniona okazja. Później pytamy, czy jej powód nadal obowiązuje. To kierunek badań, nie deklaracja zaimplementowanej funkcji. W szczególności decyzja „się poprawi” nie powinna wynikać wyłącznie z tego, ile pozycja już straciła. Gdy badamy zarządzanie otwartą pozycją, potrzebujemy nowych informacji dostępnych w danym momencie i jasnego rozróżnienia między zachowaniem systemu a ustalonym z góry końcem testu.

<a name="chapter-07"></a>

## 7. Jak odróżniamy ciekawy wynik od dowodu

![Ilustracja 7: Jak odróżniamy ciekawy wynik od dowodu](figure-07-evidence.svg)

*Pomysł powstaje na jednych danych, a sprawdzamy go na innych.*

Najpierw formułujemy pytanie, które da się obalić. „Czasami rynek A pomaga” to obserwacja bez wyraźnej granicy. „W porównywalnych zdarzeniach dołożenie informacji z A poprawia wynik po kosztach względem wariantu bez A” to już coś, co może nie przejść testu. Trzeba jeszcze ustalić z góry, co uznamy za porównywalne zdarzenie i co znaczy poprawa. W publicznym dzienniku opisujemy tę zasadę, nie ujawniamy prywatnych kryteriów.

Kolejny krok to oddzielenie okresu, na którym powstał pomysł, od okresu, na którym go oceniamy. Jeżeli widzimy wynik i poprawiamy regułę, ta część danych przestaje być nowa. Może służyć do dalszej nauki, ale nie jest już niezależnym sprawdzianem. Ten problem pogłębia się, gdy przeglądamy wiele wariantów i opowiadamy tylko o tym najlepszym. O nadmiernym dopasowaniu testów historycznych piszą [Bailey i współautorzy](https://escholarship.org/uc/item/4w1110bb).

Ważna jest też niezależność obserwacji. Pięć kolejnych ruchów wokół tej samej informacji nie musi oznaczać pięciu niezależnych dowodów. Dziesięć aktywów, które ruszyły po jednej wiadomości, może powiedzieć bardzo dużo o jednym zdarzeniu, ale mało o tym, czy zależność wróci miesiąc później. Dłuższy raport nie rozwiąże tego sam z siebie. Potrzebne są inne zdarzenia, inne okresy i jawne ograniczenia interpretacji.

Sprawdzamy, co dzieje się po zmianie warunków. Czy wniosek przetrwa nieco gorsze wykonanie? Czy zależy wyłącznie od jednego wyjątkowego dnia? Czy jest wyciągnięty z rynku, który przez cały badany okres rósł? Czy strata w kilku gorszych przypadkach nie znosi zysku z wielu małych udanych prób? Analiza wrażliwości ma szukać punktu, w którym pomysł przestaje działać. Nie jest konkursem na znalezienie najładniejszej tabeli.

Jeśli wynik jest ujemny lub niejasny, mamy kilka możliwych uczciwych raportów. „W tej próbie wariant przegrywał po kosztach” jest silniejsze niż „mamy za mało danych”. Obie odpowiedzi są czymś innym niż „test techniczny nie mógł się wykonać”. Ważne, by nie traktować żadnej z nich jako automatycznego dowodu, że pomysł jest niemożliwy albo że „na pewno zadziała po dopracowaniu”. Zapisujemy zakres rozstrzygnięcia.

### Co nas przekona mniej, a co bardziej

Mniej przekona nas jedna zyskowna transakcja, screenshot z dobrego tygodnia, wysoka trafność bez wartości strat i zysków albo ładny wynik na danych, na których zbudowano regułę. Bardziej przekona nas raport, w którym z góry wiadomo, co porównywano, widać także nieudane przypadki i wynik utrzymuje się na nowych danych po realistycznych kosztach. Nawet wtedy nie obiecujemy, że warunki się nie zmienią.

<a name="chapter-08"></a>

## 8. Trzy publiczne studia przypadku

![Ilustracja 8: Trzy publiczne studia przypadku](figure-08-cases.svg)

*A: krypto i ropa. B: prąd i wiatr. C: uniknięte straty a pominięte zyski.*

Wszystkie liczby w poniższych scenariuszach są wymyślone. Nie są fragmentami prywatnego dziennika NUMFECT, konfiguracją strategii ani wskazaniem, kiedy składać zlecenia.

### A. Krypto w weekend, ropa w poniedziałek

W sobotę pojawia się ważna informacja. Otwarte krypto spada. Ropa otwiera się w poniedziałek wyżej niż w piątek. Na wspólnym wykresie łatwo powiedzieć, że krypto „uprzedziło” ropę. Ale oba ruchy mogły wynikać z tej samej wiadomości. W sobotę krypto dało pierwszy widoczny odczyt, bo było otwarte, podczas gdy ceny użyte w przykładzie dla ropy nie były wtedy dostępne.

**Pytanie do testu:** po poniedziałkowym otwarciu czy sobotni ruch dostarcza czegoś ponad publiczny kontekst i samą lukę otwarcia? Jeśli największa zmiana ropy nastąpiła między piątkiem a poniedziałkiem, nie przypisujemy jej do transakcji otwartej dopiero w poniedziałek. Porównujemy wyłącznie ruch, który został po pierwszej wykonalnej cenie.

**Co mogłoby obalić pomysł:** po uwzględnieniu informacji wspólnych i kosztów dodatkowy odczyt z krypto nie poprawia wyniku. Nawet jeśli obraz wygląda efektownie, nie ma podstawy do twierdzenia o przewadze. Odczyty dzienne, takie jak [seria spot Brent w EIA](https://www.eia.gov/dnav/pet/hist/rbrteD.htm), pomagają opisać kontekst, ale nie ustalają ceny wykonania konkretnego instrumentu.

### B. Tani prąd w sobotę i słaby wiatr

Wyobraź sobie, że w piątek średnia cena prądu na dobę dostawy wynosi 400 zł/MWh, a w sobotę 240 zł/MWh. Ktoś uznaje, że na pewno powrócił wiatr. Tymczasem przykładowa prognoza wiatru pozostaje słaba, ale przewidywany popyt w weekend spada. Ktoś inny zauważa, że w sąsiedniej strefie też było taniej, i dopisuje jednostronną przyczynę. Może mieć rację, ale z samych dwóch średnich tego nie wiemy.

**Pytanie do testu:** czy przy porównywalnych prognozach wiatru i słońca zmiana przewidywanego popytu pomaga wyjaśnić zmianę ceny? Przydaje się rozdzielenie prognoz dostępnych przed aukcją, informacji o otoczeniu rynku i faktycznych danych z dnia dostawy. Rozdzielamy też ceny w strefach: powiązanie nie oznacza, że są to identyczne produkty ani że każda zmiana miała tę samą przyczynę.

**Co mogłoby obalić pomysł:** po uwzględnieniu innych zmian weekendowy efekt zanika albo podobne prognozy dawały odmienne wyniki w kolejnych sesjach. Jedna przekonująca sobota nie ustanawia reguły. Takie badanie jest użyteczne nawet wtedy, gdy prąd pozostaje dla nas wyłącznie źródłem obserwacji.

### C. Filtr, który unika strat i usuwa zyski

Załóżmy, że badamy 20 fikcyjnych okazji. Bez dodatkowego warunku wynik wynosi +12 zł po kosztach. Po dodaniu filtra pomijamy osiem pozycji, w tym kilka stratnych. W sumie uniknięte straty wynoszą 9 zł, ale pominięte zyski wynoszą 14 zł. Nowy wariant kończy na +7 zł. W prezentacji można powiedzieć „filtr uniknął kilku strat” i nie skłamać, a mimo to wprowadzić odbiorcę w błąd przez brak drugiej połowy obrazu.

**Pytanie do testu:** czy filtr poprawia to, co faktycznie chcieliśmy poprawić? Jeśli celem był dodatkowy zysk, w tym przykładzie nie. Jeżeli celem było mniejsze maksymalne obsunięcie, sam wynik końcowy nie odpowiada na pytanie: potrzebujemy przebiegu wartości portfela i porównania ryzyka.

**Co mogłoby obalić pomysł:** filtr działa nie lepiej niż pomijanie tej samej liczby pozycji w podobnych warunkach albo efekt znika, kiedy powtarzamy próbę w innym okresie. Wtedy nie mamy dowodu, że kryterium wyboru pomijanych transakcji wnosi coś ponad samą redukcję aktywności.

### Pytanie wspólne dla trzech scenariuszy

Przy każdym przykładzie dopisz dwa zdania: „Co wiedziałem przed decyzją?” i „Co wiedziałem dopiero po wyniku?”. Jeśli drugie zdanie zmienia to, co system według historii miał rzekomo wiedzieć wcześniej, test wymaga poprawki. Potem dodaj jedno pytanie: „Jaki byłby wynik bez działania albo z prostszą decyzją?”. Te trzy kroki wierniej opisują pracę badawczą niż sam końcowy procent.

<a name="chapter-09"></a>

## 9. Co zobaczysz w raportach

![Ilustracja 9: Co zobaczysz w raportach](figure-09-report.svg)

*Notatka publiczna odpowiada na pięć pytań, w tym czego test nie dowodzi.*

Publiczna notatka ma się dać przeczytać bez znajomości kodu. Powinna odpowiedzieć na pięć pytań:

1. **Co sprawdzaliśmy?** Jeden konkretny problem, nie ogólna obietnica przewagi.
2. **Na czym?** Dane symulowane, dane historyczne albo publiczna obserwacja; jeśli to ważne, także zakres czasowy i kategorie kosztów.
3. **Z czym porównaliśmy?** Bez pozycji, z wariantem prostszym albo innym właściwym odniesieniem.
4. **Co wyszło i gdzie to się nie sprawdziło?** Także gdy wynik jest ujemny albo test nie daje rozstrzygnięcia.
5. **Czego to nie dowodzi?** Poprawne wykonanie techniczne, wynik badawczy i rentowność w realnym handlu są odrębnymi rzeczami.

Przykładowa notatka publiczna mogłaby brzmieć: „Sprawdziliśmy, czy uwzględnienie dodatkowej informacji pomagało w odtworzeniu decyzji. Na danych dostępnych po uwzględnieniu opóźnienia efekt nie utrzymał się po kosztach. Wniosek dotyczy tej próby; nie rozstrzyga zachowania w innych okresach”. Brzmienie jest mniej efektowne niż „odkryliśmy przewagę”, ale odbiorca wie, na czym stoi.

Nie będziemy sklejać z teorii wyniku, którego nikt nie zmierzył. Jeśli pojedyncza próba potrwała minutę i dała zysk na sztucznych cenach, jest nadal jedną próbą. Gdy pomnoży się ją przez liczbę minut w dobie, otrzymuje się odpowiedź na pytanie arytmetyczne, nie wynik dobowy. Rzeczywista liczba okazji, koszty i straty wymagają odrębnego pomiaru. Nie przedstawiamy hipotetycznych liczb jako marketingowej obietnicy.

Granica publikacji jest prosta: dzielimy się pytaniami, podejściem do oceny i ostrożnie opisanym wynikiem, jeżeli nadaje się do ujawnienia. Nie publikujemy kodu, prywatnych plików, parametrów i progów decyzji, konfiguracji portfeli, logów wykonawczych, danych dostępowych ani odnośników do prywatnego zaplecza projektu. Odbiorca może zrozumieć co sprawdzamy bez otrzymywania instrukcji, jak odtworzyć wewnętrzny silnik.

Na tym etapie największą wartością dla przyszłego użytkownika jest możliwość prześledzenia decyzji bez zakładania rachunku do realnego handlu. Dla projektu wartość jest równie konkretna: możemy szybciej porzucać słabe pomysły i koncentrować się na eksperymentach, które coś wyjaśniają. Tak rozumiemy postęp, nawet wtedy, gdy w danym tygodniu najważniejszy wniosek brzmi „nie wiemy jeszcze”.

<a name="chapter-10"></a>

## 10. Słownik i źródła

![Ilustracja 10: Słownik i źródła](figure-10-glossary.svg)

*Najpierw wspólne definicje, dopiero potem porównanie raportów.*

| Pojęcie | Proste znaczenie |
|---|---|
| PAPER | Symulacja z wirtualnym kapitałem, bez realnych zleceń i pieniędzy |
| Kwotowanie | Dostępna oferta kupna lub sprzedaży; nie zawsze równa ostatniej cenie |
| Spread | Odstęp między ofertą kupna a ofertą sprzedaży |
| Poślizg | Różnica między oczekiwaną ceną a ceną wykonania |
| Punkt odniesienia | Alternatywa, na tle której oceniamy wynik, np. gotówka |
| Obsunięcie | Jak mocno wartość portfela spadła od wcześniejszego szczytu |
| Wyprzedzenie | Czy obserwacja jednego rynku pomaga ocenić późniejszy ruch drugiego |
| Niezależny test | Ocena na danych, których nie użyto do wyboru reguły |
| Cena referencyjna | Wartość do obserwacji lub wyceny, niekoniecznie dostępna do zawarcia transakcji |

**Materiały do dalszej lektury:** [ENTSO-E: europejski rynek dnia następnego](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/), [EIA: dzienne odczyty Brent spot](https://www.eia.gov/dnav/pet/hist/rbrteD.htm), [NBP: terminy publikacji tabel kursów](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/), [Bailey i współautorzy: nadmierne dopasowanie testów historycznych](https://escholarship.org/uc/item/4w1110bb). To źródła edukacyjne, nie lista prywatnych dostawców danych ani informacja o aktywnych integracjach.

**Na koniec:** dobry system powinien umieć odpowiedzieć „dlaczego?”, ale również „czego nie wiem?”. NUMFECT powstaje po to, żeby obie odpowiedzi było widać obok wyniku.

[NUMFECT na X](https://x.com/NUMFECT)

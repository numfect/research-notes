# NUMFECT / RAVEXIS — anatomia decyzji

[English](README.md) · **Polski** · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**Dossier badawcze 001 | stan na 23 grudnia 2026 | LAB / PAPER**

[English](README.md) · [Rejestr pomiarów i testów](REPORT-2026-12-23.pl.md) · [Wykresy F01–F04](CHARTS.pl.md) · [Dane zbiorcze](research-evidence-20261223.json)

**Czas lektury: około 30–40 minut z zadaniami dla czytelnika.** Wszystkie zagadki oznaczone jako eksperyment myślowy korzystają z fikcyjnych danych. Wyniki badań historycznych są wyraźnie oddzielone od pomiarów technicznych i od planów. Nie ma tu kodu silnika, sekretów, parametrów wykonawczych, sygnałów inwestycyjnych ani obietnic rentowności.

## Spis treści

1. [Co próbujemy zbudować](#1-co-próbujemy-zbudować)
2. [Zaczynaliśmy bez odpowiedzi](#2-zaczynaliśmy-bez-odpowiedzi)
3. [Pierwszy sprawdzian: trzy możliwe przyszłości](#3-pierwszy-sprawdzian-trzy-możliwe-przyszłości)
4. [Od poprawnej transakcji do poprawnego systemu](#4-od-poprawnej-transakcji-do-poprawnego-systemu)
5. [Drugi as: historia, która nie wybiera zwycięzców](#5-drugi-as-historia-która-nie-wybiera-zwycięzców)
6. [Od rynku do sieci rynków](#6-od-rynku-do-sieci-rynków)
7. [Gdzie jesteśmy: liczby i nieukończona praca](#7-gdzie-jesteśmy-liczby-i-nieukończona-praca)
8. [Co powinno nastąpić dalej](#8-co-powinno-nastąpić-dalej)
9. [Pytania, których nie wolno pominąć](#9-pytania-których-nie-wolno-pominąć)

---

## 1. Co próbujemy zbudować

Na zwykłym wykresie wszystko wydaje się proste. Widać, gdzie warto było wejść, gdzie wyjść i kiedy pozostać poza rynkiem. Widać też punkty, w których ruch ceny był wyjątkowo duży. Trudność zaczyna się, gdy przesuniemy zegar wstecz. Nie wolno już oglądać całego wykresu. Nie znamy następnej świecy, kolejnego komunikatu, ceny rzeczywistego wykonania ani tego, czy dzisiejsza zależność między aktywami przetrwa jutro. Możemy mieć tylko informacje znane w danym momencie i decyzję, którą trzeba uzasadnić bez wiedzy o jej skutku.

To właśnie jest punkt wyjścia NUMFECT. Nie tworzymy kolejnego wskaźnika, który koloruje przeszłość. Chcemy stworzyć środowisko, w którym da się badać decyzję w warunkach niepewności, odtworzyć jej kontekst, rozliczyć skutki i sprawdzić, czy system rzeczywiście czegoś się nauczył. Własny model badawczy RAVEXIS ma z czasem korzystać z takiej pamięci oraz z rosnącej biblioteki danych. NUMFECT jest warstwą, która utrzymuje obserwacje, kontroluje ich jakość, wykonuje symulacje i pokazuje dowody. Nie należy mylić infrastruktury umożliwiającej naukę z dowodem, że gotowy model uczy się samodzielnie lub handluje rentownie.

### Założenia projektu

| Obszar | Założenie | Czego nie przyjmujemy na wiarę |
|---|---|---|
| Obserwacja | Rynek jest dynamiczny i połączony z innymi rynkami | Stałej korelacji ani przewagi wynikającej z samego podobieństwa wykresów |
| Czas | Decyzja korzysta tylko z informacji dostępnej wcześniej | Wiadomości i świec późniejszych, rewizji danych, nieosiągalnych cen |
| Decyzja | BUY, SELL i WAIT są równoprawnymi hipotezami w badaniu | Obowiązku wejścia w pozycję lub nieomylności modelu |
| Pamięć | Uczymy się także z porażek, rezygnacji i alternatywnych scenariuszy | Wybierania tylko korzystnych przypadków po fakcie |
| Kapitał | Wynik ekonomiczny wymaga kosztów, płynności i ograniczeń gotówki | Że suma zysków hipotetycznych pozycji jest wynikiem portfela |
| Ryzyko | Warstwa kwalifikacji może odrzucić propozycję | Że wysoka pewność modelu zastępuje udokumentowane limity |
| Nauka | Zbiory do uczenia, walidacji i oceny końcowej pozostają rozdzielone | Automatycznej poprawy wraz z liczbą zapisanych świec |
| Dowód | Wynik ma zakres, wersję, warunki i ograniczenia | Że zielona kontrolka oznacza rentowność albo gotowość do LIVE |
| Rozwój | Najpierw krypto, inne rynki jako kontekst badawczy | Potrzeby handlowania każdym instrumentem, który obserwujemy |

Praktycznie projekt można opisać sześcioma obszarami odpowiedzialności. Nie są to sześć autonomicznych osób ani deklaracja, że wszystkie funkcje są już gotowe:

- **NUMFECT** odpowiada za przepływ danych, kontrakty wejścia i wyjścia, kolejkę pracy, raporty i środowisko symulacji.
- **RAVEXIS** ma badać hipotezy, tworzyć kandydatów oraz konfrontować je z późniejszą historią. W działającym badaniu można sprawdzić także najprostszą regułę, nie tylko rozbudowany model AI.
- **HISTORIA** przechowuje rozróżnienie między tym, co było znane przed decyzją, a tym, co wiemy o jej skutkach. Ma pozwolić prześledzić sukcesy, błędy i odmowy.
- **ASSET** jest koncepcją wielohoryzontowej oceny instrumentu. Ta sama zmiana ceny może oznaczać coś innego w ciągu minuty, tygodnia i pół roku.
- **QUANT** jest warstwą ilościowej symulacji i księgowości. Sprawdza m.in. porównywalność kosztów, środków, realizacji i wyniku portfela. W LAB wykorzystujemy wspólną, przypiętą implementację zamiast tworzyć osobne niespójne liczniki zysku.
- **Nadzór i kwalifikacja ryzyka** mają być odrębne od procesu generowania pomysłów. Projekt może posiadać moduły analizy rynku, koordynacji i recenzji, ale żadna pozytywna opinia nie zastępuje wyników niezależnej kontroli.

Z tego wynika ważne rozróżnienie. System może znaleźć ciekawą anomalię, nie umiejąc jeszcze zawrzeć transakcji. Może poprawnie symulować transakcję, nie posiadając przewagi. Może też poprawnie wykryć, że nie może podjąć decyzji, bo nie ma danych. W projekcie taki wynik jest pełnoprawną informacją. Brak pozycji nie ma być usprawiedliwieniem błędu technicznego; ma być jedną z możliwych świadomych decyzji.

### Jak wyglądałyby trzy różne raporty

Wyobraźmy sobie trzy identyczne wyniki końcowe: 0 PLN. W pierwszym przypadku model dysponował wszystkim, co potrzebne, i ocenił, że po kosztach nie ma wystarczającej przewagi. W drugim nie dostał prawidłowej ceny i zablokował symulację. W trzecim zaproponował pozycję, ale zlecenie w modelu wykonania nie zostało zrealizowane. Zestawienie tych przypadków w jednej kategorii „WAIT” byłoby nieuczciwe z punktu widzenia nauki. Nie dowiedzielibyśmy się, czy ulepszać regułę, jakość danych, symulację wykonania czy niezawodność systemu.

Dlatego NUMFECT ma zachować nie tylko wynik finansowy, ale także przyczynę wyniku. Sygnał to propozycja, decyzja uwzględnia ograniczenia, a rozliczenie jest oddzielnym zdarzeniem. To trzy różne stany procesu, których weryfikacja wymaga trzech rodzajów dowodu. Gdy któregoś z nich zabraknie, raport nie może sam dopisać sobie sukcesu.

---

## 2. Zaczynaliśmy bez odpowiedzi

Punktem wyjścia nie było posiadanie sprawdzonej strategii, lecz konieczność zbudowania procedury, która uczciwie oceni pomysł. Najpierw trzeba było ustalić, jakie konkretne zdarzenie badamy. Następnie ustalić, kiedy możliwa jest decyzja i po czym oceniamy jej skutek. Dopiero na końcu można było zastanowić się, czy do podejmowania decyzji potrzebny jest rozbudowany model. Ten porządek jest ważny: nie chcemy używać sztucznej inteligencji do ukrywania pytań, na które nie mamy jeszcze odpowiedzi.

Prześledźmy postęp nie jako listę numerów wersji, lecz jako serię problemów. Wczesne etapy nie są udawanym pomiarem czasu od pierwszej linijki kodu. Każdy punkt poniżej opisuje zmianę zakresu badania, a konkretne wyniki podajemy tylko tam, gdzie jest zachowany pomiar.

| Etap | Główny problem | Co uzyskaliśmy | Co pozostało nierozwiązane |
|---|---|---|---|
| 1. Pojedynczy eksperyment | Czy potrafimy odtworzyć wejście, wyjście i koszt? | Kontrolowane cykle PAPER oraz odmowa działania w nieobsługiwanym przypadku | Trwałość, wspólny kapitał, jakość danych |
| 2. Księga i rezerwa | Czy dwie operacje mogą wydać tę samą gotówkę? | Rozróżnienie gotówki dostępnej i zarezerwowanej; testy zakupu z kosztami | Integracja wszystkich ścieżek i niezależna kwalifikacja |
| 3. Czas decyzji | Czy model przypadkiem korzysta z ceny, której nie mógł znać? | Rozdzielenie obserwacji, decyzji, możliwego wykonania i przyszłego wyniku | Rzeczywista latencja, dostępność kwotowań i skala rynku |
| 4. Trwałość | Co stanie się po przerwaniu procesu i ponowieniu? | Wybrane testy powtórzeń, awarii, migracji i odtworzenia migawki | Pełny audyt wszystkich ścieżek, także zależnych od usług zewnętrznych |
| 5. Nauka i kandydaci | Czy potrafimy rejestrować wyniki i porównywać alternatywy? | Mechanizmy kolejki, ocena kandydatów, zapis niezmiennej hipotezy i późniejszego rozliczenia w LAB | Nieprzerwane działanie rzeczywistej nauki na pełnej historii |
| 6. Wspólny silnik ilościowy | Czy porównujemy alternatywy na tej samej walucie, kapitale i zasadach kosztów? | Próba połączenia RAVEXIS z QUANT, kontrola środków i odmów | Rzeczywiste koszty, ujednolicenie interwałów, niezależny odbiór |
| 7. Biblioteka wieloparowa | Czy zbiór jest wystarczająco szeroki i uczciwie opisuje luki? | Ponad 2 mln zapisanych świec i harmonogram obejmujący 494 aktywne pary Spot | Zakończenie, weryfikacja pokrycia, odbiór zbioru i dalsze rynki |
| 8. Kwalifikacja hipotez | Czy przewaga przeżywa koszty i okresy niewykorzystane do strojenia? | Pierwsze historyczne porównania wykazały zarówno małe dodatnie wyniki, jak i straty | NIEPOTWIERDZONE; konieczne niezależne testy |

Pierwsze próby badały głównie poprawność symulacji. To mogło brzmieć mało ambitnie. Skoro chcemy budować system badawczy, dlaczego zaczynać od tego, czy potrafi odjąć prowizję i zapisać jedną transakcję? Odpowiedź jest prosta: jeżeli mechanizm księgi jest błędny, każdy późniejszy wynik będzie podejrzany. Nawet najlepszy model nie naprawi nieprawidłowości w danych o wykonaniu.

Drugim ważnym odkryciem było to, że doskonalszy model nie oznacza od razu lepszego procesu. System powinien móc zacząć od prostego wariantu, np. reguły korzystającej wyłącznie z informacji cenowych, a potem dopiero oceniać dodatkowe dane. Nie chcemy nagradzać skomplikowania. Jeżeli dorzucenie kalendarza, przepływu transakcji lub kontekstu innego rynku nie poprawia wyniku poza próbą, wartość dodatkowej informacji pozostaje niepotwierdzona. Tak samo gdy poprawia tylko liczbę wygranych, ale łącznie przynosi większą stratę.

Wraz z kolejnymi testami zmieniło się więc pytanie. Zamiast „czy silnik potrafi kupić?” stało się „czy potrafi nie kupić, kiedy nie ma podstawy lub pieniędzy?”. Zamiast „czy znalazł sygnał?” zaczęliśmy pytać, „czy da się później udowodnić, dlaczego go uznał lub odrzucił?”. Zamiast „czy po restarcie działa?” pytanie brzmi, „czy ponowienie tej samej operacji zachowuje ten sam stan bez fikcyjnego dodatkowego wyniku?”.

### Wzrost zakresu, nie procent gotowości

W ostatnim cyklu prac wybrany zestaw LAB urósł wraz z zakresem badań. Wcześniejszy odizolowany odbiór autorski miał 419/419 zaliczonych testów i manifest 123 plików. Po dołączeniu kontroli rzeczywistego problemu z oknem historii zestaw rozszerzono do 427/427. Ponowny przebieg autora 23 grudnia trwał 30,577 s. Te liczby nie oznaczają ani 100% pokrycia kodu, ani ukończenia całego produktu. Oznaczają, że dokładnie wybrany zestaw testów zaliczono w konkretnym środowisku.

Po drodze testowaliśmy także równoległość zbierania danych i przeliczania kandydatów. W oddzielnej próbie syntetycznej 21 serii po 365 dni dawało 183 960 świec; 20 par badanych z trzema modelami utworzyło 60 dopasowań. Zmierzono 54,569 s na jednej logicznej jednostce CPU w izolowanym LAB i około 76 MiB szczytowej pamięci. To informacja przydatna przy projektowaniu zasobów, nie obietnica identycznej wydajności telefonu, serwera ani całego rynku.

### Chronologia wybranych kamieni milowych

| Okres (2026) | Stan poprzedni → sprawdzony krok |
|---|---|
| Do 19 grudnia | Pojedyncze cykle PAPER → rezerwa gotówki, kontrola powtórnego rozliczenia i test wykonania po następnej dostępnej cenie. |
| 20 grudnia | Porównania historyczne → pierwsze kontrolowane odczyty środowiska demonstracyjnego; brak zleceń rzeczywistych. |
| 21–23 grudnia | Próba niezależnego zbierania danych 1h → 46/46 kwalifikowanych godzin terminowo i zweryfikowane odtworzenie migawki. |
| 22 grudnia, 23:26 CET | Kolekcja wieloparowa: 1 183 503 zapisane świece, 1273/4446 bloków obsłużonych. |
| 23 grudnia, 04:15 CET | Wybrany odbiór LAB: 419/419 testów, 123/123 plików w manifeście. |
| 23 grudnia, 16:51:44 CET | Kolekcja 2 045 973 świec i 2206/4446 bloków; w toku. |
| 23 grudnia, ponowienie autorskie LAB | 427/427, 30,577 s; niezależna kwalifikacja nadal otwarta. |

Przyrost liczby świec pomiędzy wskazanymi migawkami to **862 470 rekordów**, a obsłużonych bloków – **933**. To pomiar dwóch stanów, nie ciągła prędkość ani prognoza końca zbierania.

---

## 3. Pierwszy sprawdzian: trzy możliwe przyszłości

Na rynku nie ma wygodnej funkcji cofania czasu. Po wejściu w pozycję znamy wynik tej jednej decyzji. Nie możemy w rzeczywistości jednocześnie kupić, sprzedać i wstrzymać się, zachowując identyczne warunki bez wpływu na portfel. W badaniu da się jednak wyznaczyć alternatywne scenariusze przy tych samych założeniach. I właśnie tu pojawia się pierwszy ciekawy element naszego podejścia: pamięć skutków decyzji, a nie tylko pamięć cen.

Przy każdej hipotezie warto z góry ustalić zbiór danych dostępnych do decyzji, możliwe alternatywy, horyzont i warunki rozliczenia. Późniejsze obserwacje nie powinny zmieniać oryginalnego zapisu. Na przykład: jeśli w chwili decyzji widzimy jedynie cenę i wolumen, nie wolno po tygodniu dopisać, że model wiedział o komunikacie opublikowanym później. Alternatywny wynik SELL nie staje się historyczną transakcją; pozostaje kontrfaktycznym porównaniem w odrębnym modelu.

### Zagadka I — wygrana, której nie było

Rozważmy sztuczną próbę. Cena instrumentu wynosi 100 jednostek. Otwarcie następnej świecy, przewidziane jako punkt wykonania, jest równe 101. Po zakończeniu badanego okresu cena wynosi 102. Model widział wartość 100 i wybrał BUY. Jeden analityk mówi: „Przewidzieliśmy wzrost o 2%”. Drugi oblicza mniejszy wynik.

1. Czy dla decyzji dostępnej po zamknięciu pierwszej świecy cena 100 jest automatycznie ceną wykonania?
2. Czy różnica 102−100 jest dowodem na przewagę, jeżeli cenę 101 mogliśmy uzyskać dopiero później?
3. Jaka jest rola WAIT w takim porównaniu?
4. Co zrobić, kiedy nie mamy ceny otwarcia następnej świecy?

<details>
<summary>Rozwiązanie — kliknij dopiero po własnym namyśle</summary>

Nie można zaliczyć modelowi ruchu, który wydarzył się przed najwcześniejszą modelową ceną wykonania. Jeśli dostępne wejście to 101, zmiana do 102 wynosi około 0,9901%, a nie 2%. Koszty zmniejszają wynik dalej; rzeczywiste możliwości wykonania nie zostały tu wykazane. WAIT to oddzielny scenariusz bez wejścia, który w tym prostym modelu ma 0. Brak otwarcia następnej świecy to powód do niepełnego rozliczenia lub blokady zgodnie z kontraktem, a nie pozwolenie, żeby pożyczyć późniejszą cenę.

</details>

### Co to mówi o uczeniu

Jeśli tylko oznaczymy decyzję BUY jako „sukces”, tracimy informację o tym, czy była lepsza od innych decyzji. Przydatniej jest zachować pełny kontekst i skutek alternatyw. Oczywiście alternatywa jest wynikiem modelu, nie rzeczywistością: sprzedaż krótka w Spot bez odpowiedniego instrumentu może być niewykonalna. Zanim porównamy BUY z SELL, musimy wiedzieć, czy badamy kierunkową zmianę ceny, symulowaną pozycję, czy faktycznie dostępny instrument o określonych kosztach. Różnych kategorii nie wolno mieszać.

W testach syntetycznych badano m.in. pozycję o hipotetycznym nominale 50 PLN. Przy ruchu z 100 do 101 i modelowym koszcie 10 punktów bazowych wynik wynosi +0,45 PLN, przy 20 pb +0,40 PLN. Przy ruchu z 100 do 99, odpowiednio −0,55 PLN i −0,60 PLN. WAIT ma 0 PLN. W tej rodzinie testów chodzi jedynie o sprawdzenie arytmetyki i oddzielenie decyzji od rozliczenia. To nie jest twierdzenie, że model potrafi przewidzieć taki ruch.

| Scenariusz syntetyczny | 10 pb kosztu | 20 pb kosztu |
|---|---:|---:|
| BUY 100→101 | +0,45 PLN | +0,40 PLN |
| BUY 100→99 | −0,55 PLN | −0,60 PLN |
| WAIT | 0,00 PLN | 0,00 PLN |

Jeżeli uczymy się na takich zapisach, pytanie brzmi nie „jak często miałem rację?”, lecz „co wiedziałem, jaka alternatywa istniała, jak zmienił się wynik po przyjęciu kosztów i czego nie mogłem rozstrzygnąć?”. Po serii przypadków możemy badać, jakie podobieństwa naprawdę wpływają na wynik. Bardzo łatwo byłoby stworzyć pamięć zawierającą jedynie historię zwycięzców. Trudniej zbudować pamięć tak, by po miesiącu trzeci czytelnik mógł ocenić, czemu system uznał daną zależność za wartą dalszej pracy, a inną odrzucił.

---

## 4. Od poprawnej transakcji do poprawnego systemu

### Zagadka II — dwa poprawne zakupy, ale tylko jeden możliwy

Załóżmy 100 PLN kapitału i dwa niezależne sygnały, każdy z pozycją 50 PLN. Oba sygnały wydają się poprawne. Każda pozycja generuje jednak dodatni koszt. Analityk ocenia pierwszy sygnał osobno i uznaje go za wykonalny. Drugi analityk robi dokładnie to samo z drugim sygnałem. Czy portfel może zrealizować oba zakupy?

Oto pułapka: w pojedynczym obliczeniu dwa nominalne zakupy mieszczą się w 100 PLN. Po dodaniu kosztów przestają. Jeśli oba moduły widzą ten sam stan początkowy i niezależnie go wykorzystują, możemy otrzymać fikcyjne wykonanie i gotówkę poniżej zera. Nawet jeśli później oba rynki rosną, cały wynik portfela jest niepoprawny. Rozwiązanie nie polega na tym, żeby model prognozował ostrożniej. Problem jest w wspólnej księdze, rezerwacji i rozliczeniu.

W kontrolowanej próbie integracji QUANT × RAVEXIS zasymulowaliśmy właśnie 100 PLN kapitału i dwie intencje po 50 PLN. Jedna została wykonana, druga odrzucona; odrzucona próba nie naliczyła kosztu. Końcowa hipotetyczna wartość wyniosła 99,85 PLN. Gotówka nie spadła poniżej zera. Nie jest to dowód przewagi modelu, lecz dowód określonego zachowania księgi w jednym scenariuszu.

Dlaczego ma to znaczenie dla odbiorcy? Bo na jednym wykresie można pokazać sto hipotetycznych pozycji o równym nominale i dodać ich wyniki. Taki rezultat odpowiada na pytanie o zbiór niezależnych alternatyw. Nie odpowiada na pytanie o wspólny kapitał. Aby to zrobić, trzeba znać kolejność, zajęte środki, walutę i los każdego odrzuconego wejścia. Dopiero wtedy zysk lub strata portfela jest porównywalną miarą.

### Czego uczymy się z awarii

Inna zagadka nie ma związku z kierunkiem rynku. Proces otrzymał dane, zapisał wynik i natychmiast się zatrzymał. Po ponownym uruchomieniu otrzymuje to samo zadanie. Czy próba została już rozliczona? Jeżeli zapis i oznaczenie wykonania nie są spójne, proces może rozliczyć to samo drugi raz lub na zawsze pominąć zadanie. Można to testować, wymuszając przerwanie procesu przed i po zapisie oraz porównując stan po wznowieniu.

W wybranych kontrolowanych ścieżkach uzyskano poprawne odtworzenie i brak dodatkowego rozliczenia. Osobno sprawdzano uszkodzenia lub niepełną migrację bazy. Jednak nie przenosimy tego wyniku automatycznie na wszystkie usługi zewnętrzne, bo zewnętrzna platforma może przyjąć żądanie, zanim otrzymamy potwierdzenie. Wewnętrzny zapis bez duplikatów nie jest uniwersalną gwarancją, że każda zewnętrzna operacja wykona się dokładnie raz. Takie przypadki muszą mieć odrębny stan, procedurę uzgodnienia i regułę nieponawiania na ślepo.

Ten sposób myślenia stosujemy także do danych rynkowych. Gdy giełda zwraca stronę zawierającą poprawne świece spoza żądanego przedziału, nie można automatycznie założyć, że cała odpowiedź jest bezużyteczna, ale nie można też dowolnie jej przyjąć. Kontrola musi rozpoznać, czy rekordy są poprawne, czy nie ma duplikatów, przyszłych timestampów i naruszeń struktury. Dopiero prawidłowe rekordy należące do oczekiwanego okna mogą zostać wykorzystane. Każda niejasność powinna zatrzymać lub oznaczyć fragment danych, zamiast wypełnienia luki wymyślonym kursem.

Podczas zbierania rzeczywistej historii pojawiły się odpowiedzi z wcześniejszymi świecami oraz przejściowe błędy odczytu. Wprowadzono ograniczoną poprawkę walidacji okna, przetestowaną offline. Jednorazowy odczyt problematycznej strony potrafił zwrócić później 1000 ze 1000 oczekiwanych poprawnych świec. Zbieranie wznowiono od oczekującego bloku, bez konieczności pobierania tego, co zapisano wcześniej. To praktyczna wartość checkpointu: błędna odpowiedź nie musi zamienić wielu godzin pracy w ponawianie całej historii. Nie dowodzi to jednak, że każdy przyszły błąd uda się automatycznie rozwiązać.

---

## 5. Drugi as: historia, która nie wybiera zwycięzców

Popularna pułapka w badaniach polega na tym, że po obejrzeniu wyników wybiera się najlepszą regułę. Następnie na tym samym zbiorze przedstawia się jej rezultat jako dowód, że metoda działa. Przy tysiącach par, wielu cechach i różnych opóźnieniach bardzo łatwo znaleźć efekt, który wygląda na wyjątkowy tylko dlatego, że sprawdziliśmy wystarczająco wiele możliwości. Problem można ograniczać: wcześniej ustalać hipotezy, oddzielać okresy wyboru i oceny, kontrolować wielokrotne porównania, modelować koszty i badać inne reżimy. To nie ozdobny akapit metodologii, tylko warunek interpretacji wyniku.

Nasze podejście ma umożliwić prowadzenie pamięci różnych kandydatów, również tych przegranych. RAVEXIS nie powinna jedynie kolekcjonować momentów, w których udało się przewidzieć kierunek. Powinna mieć możliwość stwierdzenia, że dodatkowa informacja zaszkodziła, że reguła dawała efekt przy małych kosztach, ale straciła go po zaostrzeniu, albo że próbka jest zbyt mała, żeby rozstrzygnąć. Wynik ujemny nie oznacza, że porażka projektu jest ostateczna. Pokazuje, gdzie dana hipoteza nie przeszła przy określonych warunkach.

### Liczby zamiast deklaracji

W jednym z historycznych odtworzeń BTC Spot na danych z 2026 roku porównaliśmy wariant oparty na informacjach cenowych z wariantem uwzględniającym także kalendarz. Zbiór obejmował 7944 obserwacje oceny, a horyzont wynosił jedną godzinę. Każde hipotetyczne wejście modelowano jako równy nominał 50 PLN bez dźwigni i kapitalizacji. Przyjęto dwa poziomy hipotetycznych kosztów całego cyklu, 10 i 20 punktów bazowych. Wyniki są sumami równonotacyjnych hipotetycznych pozycji, a nie stanem rachunku czy krzywą wspólnego portfela. Nie uwzględniają wszystkich warunków rzeczywistego wykonania, przewalutowania, finansowania i podatków.

| Wariant | Wejścia | Wynik brutto | Koszty 10 pb | Wynik netto 10 pb | Wynik netto 20 pb |
|---|---:|---:|---:|---:|---:|
| Cena | 30 | +3,34 PLN | 1,50 PLN | +1,84 PLN | +0,34 PLN |
| Cena + kalendarz | 38 | −0,73 PLN | 1,90 PLN | −2,63 PLN | −4,53 PLN |
| WAIT | 0 | 0,00 PLN | 0,00 PLN | 0,00 PLN | 0,00 PLN |

![F03. Wrażliwość hipotetycznego wyniku na przyjęte koszty](analysis-20261223-cost-pl.png)

To interesujące przede wszystkim dlatego, że prosta historia „więcej informacji = lepsza decyzja” nie opisuje tego wyniku. W tym zbiorze dodatkowy kontekst kalendarzowy nie poprawił rezultatu; wynik wariantu już przed kosztami był ujemny. Wariant cenowy utrzymał mały dodatni wynik po wyższych kosztach, ale zmiana z +1,84 do +0,34 PLN pokazuje znaczenie przyjętych założeń. Nie stwierdzamy przewagi. Zbiór był wykorzystywany rozwojowo, więc nie jest ostatecznym nietkniętym sprawdzianem. Na podstawie takiego przykładu nie wolno szacować spodziewanego miesięcznego zysku ani ekstrapolować do większego kapitału.

W dwóch oddzielnych rodzinach prób rozwojowych horyzontu dwugodzinnego również stwierdzono negatywne wyniki. W próbce z 2026 r. obejmującej 993 przypadki oceny trzy warianty kontekstu miały odpowiednio 121, 8 i 153 hipotetyczne wejścia. Przy wyższym modelowanym koszcie wyniki wynosiły −23,99, −3,09 i −23,04 PLN. Oddzielny zbiór z 2025 r. miał 406 przypadków oceny; warianty przepływu, ceny i ich kombinacji były ujemne po modelowych kosztach. Nie wolno zestawiać dwóch okresów tak, jakby stanowiły jeden eksperyment na identycznych obserwacjach. Pełne liczby znajdują się w bieżącym [rejestrze pomiarów](REPORT-2026-12-23.pl.md).

![F04. Wyniki ujemne w dwóch odrębnych próbach horyzontu 2 h](analysis-20261223-context-pl.png)

### Zagadka III — czy wyższa trafność oznacza lepszy model?

Fikcyjna metoda A ma 80% trafności. Na każde z dziesięciu wejść osiem daje +1 PLN, dwa dają −5 PLN. Metoda B wygrywa tylko cztery razy na dziesięć. Każda wygrana daje +4 PLN, każda strata −2 PLN. Która wygląda atrakcyjniej, jeśli jako pierwszą informację pokażemy wyłącznie procent wygranych? A która ma lepszy wynik przed kosztami w tej jednej próbce? Jak zmieniłoby się porównanie, gdyby łączny koszt jednego wejścia wyniósł 0,25 PLN i nie było możliwości zrealizowania części zleceń?

<details>
<summary>Rozwiązanie</summary>

A: 8×1−2×5 = −2 PLN przed kosztami. B: 4×4−6×2 = +4 PLN przed kosztami. Po dziesięciu kosztach po 0,25 PLN A = −4,50 PLN, B = +1,50 PLN, o ile wszystkie wejścia były faktycznie wykonalne w modelu. Żaden wynik nie mówi niczego samodzielnie o przyszłości. W dodatku odmienne wielkości strat oraz przebieg ich kolejności mogą prowadzić do odmiennego obsunięcia. Porównanie jednego zysku z procentem wygranych nie opisuje całego ryzyka. Brak wykonalności wymaga osobnego zdarzenia, nie doliczenia wybranych fikcyjnych rezultatów.

</details>

Istotny jest następny krok: gdy metoda B pokona A i WAIT w próbie rozwojowej, nie dostaje automatycznie statusu zwycięzcy. Dopiero nowy okres, wcześniej wyznaczone kryteria i kontrola wykonania umożliwią sformułowanie mocniejszego wniosku. Gdybyśmy po obejrzeniu testu zmienili rozmiar ruchu, czas utrzymania i warunki doboru, ten test przestałby być nowy. Istnieje uczciwe miejsce na poprawki: wracają do fazy uczenia i wymagają kolejnej niezależnej próby.

---
## 6. Od rynku do sieci rynków

Załóżmy, że dwa aktywa są silnie skorelowane. Zwykle poruszają się w tym samym kierunku, a gdy pierwszy z wykresów gwałtownie rośnie, drugi wygląda niemal identycznie. Intuicja podpowiada, że wystarczy obserwować pierwszy i handlować drugim. Ale podobne wykresy nie wystarczą. Obydwa aktywa mogły zareagować na tę samą wiadomość. Na jednym mogło dojść do transakcji wcześniej, bo ma większą płynność. Na drugim pierwszy zarejestrowany ruch może pojawić się później tylko dlatego, że dane dotarły z opóźnieniem. Może być też tak, że oba rynki są otwarte w różnych godzinach albo cena jednego instrumentu jest kwotowana w innej walucie.

Nie szukamy więc wyłącznie korelacji. Interesuje nas możliwa **nieproporcjonalność**: czy pewien ruch jest inny niż zwykle w podobnych warunkach? Czy relacja powtarza się po zmianie skali zjawiska, w innym okresie i przy innym poziomie zmienności? Czy istnieje chwila, w której informacja jest już dostępna w A, a B jeszcze nie odzwierciedlił konsekwencji? Czy obserwacja A mówi coś nowego ponad informację dostępną z samego B? I najważniejsze: czy po uwzględnieniu opóźnienia i kosztów jakakolwiek wartość jeszcze pozostaje?

Nie potrzebujemy zakładać, że B zawsze podąża za A. Może zwykle reagować równocześnie, ale zmieniać się pozornie później przy małym obrocie. Może reagować silniej w kryzysie, niż w zwykłym okresie. Może też wykazywać efekt tylko po jednej stronie ruchu. Takie przypadki są interesujące jako hipotezy, nie jako instrukcje zawarcia transakcji. Ich porównanie wymaga uporządkowanych zdarzeń, warunków wejściowych i późniejszych skutków.

### Zakres obserwowanych rynków

| Obszar | Przykładowe pytanie | Priorytet |
|---|---|---|
| Krypto Spot | Czy różna płynność i relacja do BTC zmieniają reakcję innych aktywów? | Obecna kolekcja i PAPER |
| Krypto Futures | Kiedy ceny kontraktu i Spot rozchodzą się, jaką rolę mają funding i otwarte pozycje? | Kolejny planowany zbiór, osobno od Spot |
| Inne giełdy krypto | Czy różnice cen i czasów reakcji są powtarzalne, a nie skutkiem zegara lub sieci? | Po sprawdzeniu kompletności i źródeł |
| Forex | Czy zmiana dolara, wspólne szoki walutowe i sesje pomagają opisać kontekst krypto? | Wyłącznie planowane badania porównawcze |
| Indeksy, złoto, obligacje i wybrane dane makro | Czy zmiana apetytu na ryzyko, kosztu kapitału lub otoczenia makro pomaga wyjaśnić zmianę reżimu? | Wyłącznie planowane badania |
| Inne obserwowalne nisze | Czy istnieją wyraźnie opisane nieproporcjonalności i możliwe do obalenia wyjaśnienia? | Osobne badania po kwalifikacji danych |

Pierwszy obszar jest już realizowany w zakresie kolekcji. Pozostałe są kierunkami rozwoju. Nie deklarujemy integracji z giełdami, których dostępności, pokrycia i ograniczeń jeszcze nie sprawdziliśmy. Nie oznacza to planu handlu wszystkimi obserwowanymi rynkami. Dane z innej klasy aktywów mogą pomóc ocenić kontekst krypto bez zawierania jakiejkolwiek transakcji na tej klasie.

Wybór kontekstu nie jest przypadkowy. Badania [MFW dotyczące cyklu krypto i polityki pieniężnej USA](https://www.imf.org/en/Publications/WP/Issues/2023/08/04/The-Crypto-Cycle-and-US-Monetary-Policy-534834) oraz [zależności między krypto i rynkami finansowymi](https://www.imf.org/en/Publications/WP/Issues/2023/09/30/New-Evidence-on-Spillovers-Between-Crypto-Assets-and-Financial-Markets-539476) dostarczają powodów, żeby badać takie powiązania. Nie wynika z nich, że NUMFECT odkrył własną przewagę ani że te zależności zawsze występują w tych samych warunkach. Pokazują raczej, że traktowanie krypto jako zupełnie oderwanego od reszty świata może być zbyt uproszczone.

### Zagadka IV — trzy zegary, dwa rynki, jedno złudzenie

Eksperyment myślowy. Rynek A handluje cały weekend, B jest zamknięty. Ważne wydarzenie gospodarcze pojawia się w sobotę o 11:00. A spada o 4%. B otwiera się w poniedziałek na poziomie o 3% niższym niż w piątek. W ciągu poniedziałku od pierwszej dostępnej ceny B rośnie o 1%. Czy osoba, która zobaczyła sobotni spadek A i weszła w krótką pozycję dopiero przy otwarciu B, może zaliczyć sobie 3% poniedziałkowej luki?

<details>
<summary>Rozwiązanie</summary>

Nie, jeżeli luka nastąpiła przed pierwszą osiągalną ceną wykonania. Trzeba odróżnić czas zdarzenia, moment kiedy informacja była dostępna i czas pierwszej możliwej transakcji. Różne kalendarze handlu mogą wytworzyć pozorne wyprzedzenie na wykresie. W tej sztucznej sytuacji ruch po otwarciu B był wręcz przeciwny do pozycji krótkiej. Warto zbadać, czy A przekazuje informację o czymś, co pozostaje do wycenienia po otwarciu B, ale nie można przypisać hipotetycznemu wejściu ruchu z okresu zamknięcia rynku. Ani zaobserwowanie wyprzedzenia, ani korelacja nie dowodzą jego przyczyny.

</details>

### Horyzont sekundowy i półroczny nie są jednym zagadnieniem

Wiele rzeczy można badać w jednej godzinie; nie wszystko. Dane godzinowe pokazują pewien agregat ruchu w godzinie. Nie mówią, czy przewaga w sekundach istniała przez pięć sekund czy zniknęła przed pojawieniem się pierwszej dostępnej oferty. Do takich pytań potrzebujemy odrębnych danych o transakcjach, kwotowaniach, czasie zdarzenia na giełdzie i czasie faktycznego odbioru przez system. W dotychczasowych testach technicznych sprawdzaliśmy m.in. rozróżnienie opóźnienia sieci od opóźnienia rzeczywistej reakcji rynku. Nie mamy na tej podstawie potwierdzonej możliwości zarabiania w sekundach.

Długie horyzonty są jeszcze innym zagadnieniem. Informacja gospodarcza może zmieniać warunki stopniowo, wpływać na decyzje w różnych okresach i mieć skutki w innych klasach instrumentów. Nie możemy po prostu wielokrotnie zastosować prognozy następnej minuty i nazwać tego prognozą na sześć miesięcy. Dla długiej hipotezy potrzebujemy dłuższego kontekstu, innych danych, osobnych zakresów ważności i sposobu rozliczania wyniku. Im dłuższy horyzont, tym więcej konkurencyjnych przyczyn i większe ryzyko, że warunki się zmienią.

To właśnie koncepcja ASSET. Ocena instrumentu ma przechowywać odrębne hipotezy czasu krótkiego, średniego i długiego. Jedna może wskazywać krótkoterminowy spadek, inna hipoteza o tygodniach może pozostać dodatnia. System nie powinien automatycznie rozstrzygać takiego konfliktu przez uśrednianie kierunku. Powinien wiedzieć, na jaki okres została sformułowana każda hipoteza, w jakim zakresie ma znaczenie, co może ją unieważnić i kiedy będzie można ocenić jej wynik. Nie można nazwać długoterminowej decyzji złą tylko dlatego, że wynik po godzinie jest przeciwny. Nie można też przesuwać terminu rozliczenia bez końca, aby ratować wcześniejszą ocenę.

| Horyzont | Właściwe pytanie | Niezależny warunek |
|---|---|---|
| Sekundy – minuty | Różnice kwotowań, opóźnienia, mikrostruktura | Dane zdarzeniowe, płynność i mierzalna latencja |
| Godziny – dni | Ruch względny, reakcje na informację, zmiana krótkiego reżimu | Spójny czas i porównanie po kosztach |
| Tygodnie – miesiące | Relacje makro, cykle, względna wycena w różnych otoczeniach | Zdefiniowany długi okres, brak przyszłych rewizji, odrębna walidacja |

Późniejsze badanie automatyzacji i AI na rynkach również nie może zaczynać się od gotowej odpowiedzi. Handel algorytmiczny istniał przed popularyzacją modeli generatywnych. Nie przypisujemy jednego dnia, od którego cały rynek rzekomo działa inaczej. Można postawić hipotezy o zmianie czasu trwania odchyleń, szybkości reakcji, stabilności korelacji lub relacji pomiędzy uczestnikami. Aby przypisać zmianę upowszechnieniu AI, należy rozważyć inne, równoczesne przyczyny: zmiany infrastruktury, regulacji, płynności, uczestników i warunków gospodarczych. To kolejny otwarty kierunek, nie stwierdzona anomalia.

---

## 7. Gdzie jesteśmy: liczby i nieukończona praca

Na dzień 23 grudnia 2026 r. mamy oddzielne strumienie dowodów. Poniższe wartości są migawkami lub pomiarami konkretnych prób, nie wspólnym procentem gotowości produktu.

### 7.1. Rzeczywista historia rynku

O godz. 16:51:44 CET zapisano 2 045 973 rekordy zamkniętych świec godzinowych Spot. Plan obejmował 494 aktywne pary i 4446 bloków zapytań dla rocznego okna. Nominalna maksymalna liczba świec przy pełnych 365 dniach wszystkich par wynosi 4 327 440. To nie jest oczekiwana liczba rzeczywiście dostępnych danych: niektóre pary notowane są krócej, mogą występować braki, a historycznie wycofane pary wymagają odrębnego rozpatrzenia.

![F01. Rzeczywisty przebieg zbierania danych i stan bloków](analysis-20261223-collection-pl.png)

| Kategoria migawki | Liczba |
|---|---:|
| Pełne bloki | 2090 |
| Częściowe bloki | 34 |
| Zakończone bez danych | 82 |
| Oczekujące | 2240 |
| Obsłużone łącznie | 2206 / 4446 (49,62%) |

Procent obsłużonych bloków obejmuje bloki częściowe i bez danych. Nie jest więc procentem kompletności świec. Na wykresie górnym widzimy punkty zarejestrowane w określonych chwilach, łączone linią dla czytelności. Nie jest to ciągły pomiar każdej sekundy ani prognoza końca zbierania. Po tej migawce kolektor ponownie wymagał jednorazowego sprawdzenia odpowiedzi, a odczyt zwrócił prawidłowe dane. Brak najnowszego pełnego odbioru nie pozwala nam podać końcowej liczby zebranych świec. Nie ukrywamy tego za szacunkami.

### 7.2. Osobna próba infrastruktury

W kontrolowanej próbie zbierania godzinowego oceniono 46 kwalifikowanych godzin. Wszystkie 46 zostały zebrane w wymaganym czasie, bez luk w kwalifikowanym przedziale. Zmierzony percentyl p95 opóźnienia wyniósł 15,202 s przy progu protokołu p95 ≤ 60 s. Końcowa migawka zawierała 141 zamkniętych świec, łącznie z danymi początkowymi. Integralność migawki i odtworzenie raportu przeszły kontrolę. Nie wykonano kontrolowanej próby restartu serwera w tym przebiegu, więc nie przypisujemy temu testowi dowodu, którego nie dostarczył.

![F02. Zmierzony p95 porównany z limitem protokołu](analysis-20261223-latency-pl.png)

To miara zdolności zbierania i przechowywania informacji w określonym środowisku testowym. Nie ma związku bezpośrednio z czasem rzeczywistego wykonania zlecenia, ilością pieniędzy ani trafnością kierunku kolejnej świecy.

W osobnym strumieniu BTC PAPER o 17:11 CET raport obejmował 162 świece, 18 decyzji, 18 rozliczonych i 0 oczekujących. Zarejestrowano zero zleceń giełdowych, a model nie został wypromowany. To nowszy odczyt niż zamrożony w tabeli szczegółowego raportu stan 161 świec z 16:07 CET. Tych odczytów nie należy mieszać ani dodawać. Samo rozliczenie 18 decyzji nie potwierdza 18 trafień, 18 rzeczywistych transakcji czy jakiegokolwiek zysku.

### 7.3. Rejestr dowodów

| Dowód | Wynik | Warunek następnej decyzji |
|---|---:|---|
| Wybrany zestaw offline LAB | 427/427, ponowny przebieg autora | Niezależny odbiór źródeł i testów |
| Publiczne kontrole spójności agregatów | 9/9 | Zgodność opublikowanych liczb, nie niezależny audyt silnika |
| Przestrzeń obserwacji | 494 par Spot, roczne okno, kolekcja w toku | Audyt pokrycia, integralności i znanych luk |
| Próba niezawodności zbierania | 46/46 godzin, p95 15,202 s | Dłuższy test i kontrola awarii/recovery |
| PRAKTYKA PAPER | 18/18 rozliczeń, 0 zleceń | Oddzielna weryfikacja rzeczywistego treningu i kosztów |
| Historyczny wynik netto | Warianty dodatnie i ujemne | Walidacja prospektywna; przewaga NIEPOTWIERDZONA |
| Realny handel | Nie zakwalifikowano | Bramka pozostaje BLOCK |

Opublikowaliśmy dane zbiorcze oraz program weryfikujący ich spójność. Każdy może uruchomić `python verify_public_report.py` bez zależności i sprawdzić podział kolejki, chronologię migawek, koszty, wyniki syntetyczne i inne zależności arytmetyczne. Nie publikujemy wewnętrznego silnika, pełnych danych ani prywatnych artefaktów. Jest to sposób sprawdzenia publicznej prezentacji, a nie obietnica niezależnego odtworzenia całego eksperymentu.

---

## 8. Co powinno nastąpić dalej

Najbliższy etap musi pogodzić dwa cele. Nie chcemy czekać na doskonałą bibliotekę wszystkich możliwych rynków zanim zaczniemy cokolwiek badać. Nie chcemy też uczyć modelu na niedostępnych lub błędnych danych tylko dlatego, że zbiór ma już milion rekordów. Rozwiązanie koncepcyjne to osobne, zweryfikowane porcje historii. Po poprawnym odbiorze fragmentu można prowadzić ograniczone badania, zachowując pochodzenie danych, zakres i czas ich pozyskania. Kolektor może kontynuować swój zakres niezależnie od procesu badań. To plan architektury równoległej pracy, jeszcze nie dowód całodobowej, niezależnej nauki w działającym produkcie.

### Etapy kwalifikacji

| Kolejny etap | Mierzalny warunek odbioru | Co pozostaje zablokowane |
|---|---|---|
| Ukończenie historii Spot | Końcowy stan każdego bloku, jawne luki, zgodność walidacji i odtwarzalna kopia | Promocja modelu na danych bez pełnego odbioru |
| Uczenie z izolowanych porcji | Każdy zaakceptowany fragment ma identyfikator, źródło, zakres i kontrolę czasu; wynik powtarzalny | Nadpisywanie historii po ocenie modelu |
| Futures oraz inne giełdy | Osobne katalogi, wspólne jednostki i zgodne znaczniki czasu, jawna dostępność dodatkowych danych | Mieszanie cen Spot i kontraktu jak jednej serii |
| Test wielohoryzontowy | Odrębne hipotezy, koszty i okresy rozliczeń; sprawdzenie poza próbą, dostosowane do horyzontu | Ekstrapolowanie sekundowego efektu do długiego horyzontu |
| Niezależna kwalifikacja | Osobny wykonawca odtwarza zachowane testy, kwalifikuje dane i raportuje błędy z dowodami | Automatyczna promocja modelu |
| PAPER/DEMO | Pełny cykl decyzja–wykonanie symulowane–rozliczenie, z limitami i testami awarii | Zlecenia LIVE bez odrębnych warunków i zgody |

Kolejność ma znaczenie, lecz nie zakładamy sztucznego terminu końca. Liczba i zakres źródeł są ograniczone realną przepustowością, jakością, możliwością bezpiecznego przechowania oraz warunkami wykorzystania danych. Chcemy rozszerzać historię godzinową do kilku lat, tam gdzie jest dostępna; dla najstarszych aktywów warto rozważyć dłuższe okresy. Należy jednak pamiętać o instrumentach, które przestały istnieć. Gdy wybierzemy tylko aktywne dzisiaj pary i cofniemy się o pięć lat, łatwo stworzyć badanie złożone z ocalałych. Tak zebrana próba nie jest pełnym przekrojem dawnego rynku.

Na poziomie danych planowany jest zbiór Futures, w którym ceny transakcyjne kontraktu, mark price, wskaźnik odniesienia, funding, open interest i ewentualne dane o likwidacjach pozostają poprawnie opisane i rozdzielone od Spot. Nie każda giełda udostępnia pełną wieloletnią historię tych danych. Sam fakt, że połączenie udostępnia świecę, nie dowodzi dostępności wszystkich innych obserwacji. Braki powinny być widoczne od momentu pozyskania, przez uczenie, aż po raport.

### Co oznaczałaby udana kwalifikacja modelu?

Nie chodzi nam o DODATNI P&L w jednej tabeli. Chodzi o zbieżny zestaw dowodów. Najpierw kandydat powinien pokazać, że dane używane do nauki nie zawierają wiedzy o przyszłych decyzjach. Następnie jego wynik trzeba porównać z prostszym modelem i z WAIT na tym samym dostępnym okresie. Późniejsze niezależne sprawdzenie powinno wytrzymać rozsądnie gorsze założenia kosztowe, różne warunki rynku i zmianę dostępności. Wariant nie powinien opierać całego wyniku o jeden nietypowy dzień. Wreszcie, gdy badamy kilka instrumentów jednocześnie, wynik musi korzystać z jednej kontrolowanej księgi gotówki, rezerw i hipotetycznych kosztów, a nie sumy niezależnie optymalizowanych transakcji.

Uczciwy protokół może zakończyć się słowami „nie potwierdziliśmy przewagi”. To poprawne zakończenie badania, nie porażka dokumentacji. Jeżeli po niezależnym sprawdzianie okaże się, że dodatkowe źródło informacji nie pomaga, ważne jest zachowanie zarówno tej odpowiedzi, jak i warunków, w których uzyskano wynik. Być może następne badanie wykorzysta inny okres albo inną hipotezę. Nie chcemy ponownie badać tej samej wersji na tych samych danych i nazywać tego nową wiedzą.

W przyszłości użytkownika może interesować panel, w którym da się zlecić zbieranie, naukę albo konkretny eksperyment opisany naturalnym językiem. Taka funkcja powinna tłumaczyć polecenie na jawne, sprawdzalne warunki: źródła, okres, limit zasobów, sposób porównania i kryterium zakończenia. Sam tekst polecenia nie jest potwierdzeniem poprawnej strategii ani podstawą do samodzielnego otwierania zleceń. Panel powstaje jako kierunek rozwoju, nie aktualnie potwierdzony produkt.

---

## 9. Pytania, których nie wolno pominąć

W trakcie pracy często okazywało się, że odpowiedź na jedno pozornie proste pytanie zależy od następnego, którego początkowo nie zapisaliśmy. To jest dla nas ważniejsze niż efektowna deklaracja odkrycia tajemnicy rynku. Nie twierdzimy, że inni badacze nigdy nie rozważali tych problemów. Naszą ambicją jest połączyć je w spójnym procesie: od danych, przez decyzję, do rozliczenia i oceny własnego błędu. Taki proces można sprawdzić, poprawić i obalić jego wcześniejsze wnioski.

Poniżej dziewięć pytań, które chcemy umieć postawić każdemu kandydatowi. Czytelnik może spróbować wykorzystać je do oceny dowolnego systemu lub symulacji, bez konieczności przyjmowania naszych pomysłów na wiarę.

1. **Kiedy?** Jaki jest pierwszy moment dostępności informacji, a jaki moment wykonalności działania? To może całkowicie zmienić wynik pozornego wyprzedzenia.
2. **Co naprawdę mierzono?** Czy prezentowana cena jest transakcją, kwotowaniem, wartością referencyjną, czy wersją historyczną odczytaną później? Czy dwa porównywane instrumenty rzeczywiście przedstawiają tę samą ekonomiczną ekspozycję?
3. **Z czym porównujemy?** Czy rozbudowana metoda jest lepsza niż brak pozycji albo prostsza reguła w tym samym okresie, przy tych samych kosztach i dostępności?
4. **Ile prób wykonano?** Czy raport pokazuje wszystkie sprawdzone hipotezy, czy jedynie jedną, która wygląda dobrze? Czy zebrane przypadki są niezależne, czy wiele z nich pochodzi z tego samego zdarzenia?
5. **Co dzieje się po kosztach?** Jak wygląda wynik przy wyższej prowizji, opóźnieniu, gorszej płynności i odmowie wejścia? Czy koszty zostały naliczone raz, we właściwej walucie?
6. **Kto ponosi ryzyko?** Czy posługujemy się niezależnymi hipotetycznymi pozycjami, czy wspólnym portfelem? Czy wszystkie pozycje mogły rzeczywiście zmieścić się w kapitale modelu?
7. **Co się stanie przy awarii?** Czy brak danych, restart i ponowne zadanie grożą zdublowaniem wyniku, zmianą wcześniejszej decyzji lub fikcyjnym rozliczeniem?
8. **Czy efekt trwa?** Czy działa w innym okresie, przy odmiennych warunkach, niezmienionej regule oraz innych obserwacjach, których nie użyto do doboru? Jeśli efekt przestał działać, czy system potrafi go odrzucić?
9. **Co powinna zrobić inteligencja, gdy nie wie?** Czy ma potrafić jawnie powiedzieć „insufficient data”, „hipoteza nierozstrzygnięta” lub „WAIT”? Jak ma odróżnić własną niepewność od technicznego błędu albo braku uprawnień?

### Ostatnia zagadka — model widzi 1000 okazji

Wyobraźmy sobie, że zestaw wielorynkowy pozwala wygenerować 1000 potencjalnych reguł. Po przetestowaniu wszystkich na tej samej historii dziesięć jest dodatnich. Pięć z nich daje bardzo dobre wyniki. Jednocześnie prosty benchmark WAIT daje 0. Zespół prezentuje wyłącznie pięć zwycięskich reguł i chce od razu zakwalifikować je do nowego portfela. Jakiego najważniejszego dowodu jeszcze brakuje?

<details>
<summary>Rozwiązanie i dalszy eksperyment</summary>

Nie znamy efektu selekcji spośród 1000 prób. Pięć najlepiej wyglądających wariantów mogło powstać wskutek przypadkowych odchyleń; wybór został dokonany na podstawie tych samych danych, których używamy jako dowodu. Najpierw trzeba traktować znalezione reguły jako kandydatów, zamrozić je i określić warunki niezależnego sprawdzenia. Ocena musi objąć także wielokrotność prób, koszty, dostępność, porównanie z WAIT i prostymi alternatywami oraz wspólną księgę portfela. Jeżeli pięć reguł nie przejdzie sprawdzianu, nie można wrócić i zmienić kryteriów tak, by podtrzymać ich status na tym samym okresie.

</details>

Najbardziej obiecująca rzecz w takim podejściu nie polega na wiedzy, która jest tajna. Polega na możliwości skonstruowania eksperymentu, który potrafi wykazać nam błąd, i zachowania tej informacji w pamięci na kolejne próby. Na tym chcemy opierać przyszłe wyniki RAVEXIS. W tej publikacji pokazaliśmy uzasadnienie, zakres techniczny, kilka rzeczywistych pomiarów, hipotetyczne wyniki i pytania, na które jeszcze nie mamy odpowiedzi. To pozwala odróżnić rozwijany projekt od gotowej usługi oferującej zweryfikowaną przewagę. Dopiero zachowane wyniki oraz kryteria odbioru mogą zmienić ten stan.

**Status końcowy: LAB / PAPER. Dane: w toku. Wybrane testy: 427/427. Niezależna kwalifikacja: oczekuje. Przewaga: niepotwierdzona. Realny handel: BLOCK.**

### Metoda i źródła

- [Aktualny rejestr pomiarów, warunków i ograniczeń](REPORT-2026-12-23.pl.md)
- [Wykresy F01–F04](CHARTS.pl.md) oraz [opublikowane agregaty liczbowe](research-evidence-20261223.json)
- [Weryfikator publicznych agregatów](verify_public_report.py) — 9 wybranych kontroli spójności opublikowanych liczb; nie kod silnika.
- [MFW: The Crypto Cycle and US Monetary Policy](https://www.imf.org/en/Publications/WP/Issues/2023/08/04/The-Crypto-Cycle-and-US-Monetary-Policy-534834)
- [MFW: New Evidence on Spillovers Between Crypto Assets and Financial Markets](https://www.imf.org/en/Publications/WP/Issues/2023/09/30/New-Evidence-on-Spillovers-Between-Crypto-Assets-and-Financial-Markets-539476)
- [Bailey i współautorzy: The Probability of Backtest Overfitting](https://scholarworks.wmich.edu/math_pubs/42/)

Publikacja przedstawia projekt badawczy, nie usługę doradztwa inwestycyjnego. Kod wykonawczy, parametry decyzyjne, ustawienia kont, dane dostępowe i surowe prywatne artefakty nie są publikowane.

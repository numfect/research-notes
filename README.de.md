# NUMFECT | Was hat der Markt bereits eingepreist?

[English](README.md) · [Polski](README.pl.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · **Deutsch** · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**Keine Position ist auch eine Position.**

NUMFECT ist ein Prototyp, mit dem sich Entscheidungen testen lassen, ohne echtes Geld zu riskieren. Dieser öffentliche Leitfaden erklärt, was wir auf den Krypto- und Devisenmärkten sowie auf weniger beachteten Märkten verfolgen, was für uns als Beleg zählt und weshalb wir das Eingehen einer Position mit dem Abwarten vergleichen. Alle Zahlenbeispiele sind fiktiv. Der Leitfaden enthält weder Quellcode noch Ausführungsregeln oder private Testergebnisse.

**Lesezeit: rund 30 Minuten, einschließlich der Beispiele und Kurzaufgaben.**

### Inhalt

1. [Was wir entwickeln und wo wir stehen](#chapter-01)
2. [Was wir beobachten](#chapter-02)
3. [Was zum Entscheidungszeitpunkt bekannt war](#chapter-03)
4. [Eilt ein Markt einem anderen voraus?](#chapter-04)
5. [Was nach den Kosten übrig bleibt](#chapter-05)
6. [Wann Abwarten sinnvoll ist](#chapter-06)
7. [Wie wir ein interessantes Ergebnis von einem Beleg unterscheiden](#chapter-07)
8. [Drei öffentliche Fallbeispiele](#chapter-08)
9. [Was Sie in unseren Berichten sehen werden](#chapter-09)
10. [Glossar und Quellen](#chapter-10)

<a name="chapter-01"></a>

## 1. Was wir entwickeln und wo wir stehen

![Abbildung 1: Was wir entwickeln und wo wir stehen](figure-01-prototype.svg)

*Abbildung 1. Was wir entwickeln und wo wir stehen.*

Stellen Sie sich vor, Sie öffnen abends einen Chart. Sie sehen, wo der Kurs gefallen ist, wo er sich erholt hat und wo man „einfach hätte kaufen müssen“. Das beschreibt den Chart richtig, die damalige Entscheidung aber nicht. Am Morgen war der weitere Verlauf unbekannt. Als Sie die Veränderung bemerkten, hatte der Markt möglicherweise schon einen Großteil der Information eingepreist. Der angezeigte Kurs konnte günstiger aussehen als der Preis, zu dem tatsächlich ein Kauf möglich gewesen wäre. Und nach dem Einstieg hätten Sie nicht sicher gewusst, ob Sie warten oder aussteigen sollten.

NUMFECT soll uns zu diesem Moment zurückbringen. Wir wollen sehen, welche Informationen damals verfügbar waren, welche Entscheidung sie stützten, was die Ausführung hätte verhindern können und was nach den Kosten übrig geblieben wäre. Nutzer sollen zwischen drei Aussagen unterscheiden können: „Das System hat eine mögliche Gelegenheit erkannt“, „der Simulator hat eine Position eröffnet“ und „die Position hat Geld verdient“. Das wird leicht miteinander verwechselt.

Wir beginnen mit Kryptowährungen im **Simulationsmodus**, also mit virtuellem Geld. Der Prototyp hat einen kontrollierten Ablauf aus Kauf, Verkauf und Gebührenabrechnung durchlaufen. In einem anderen Test eröffnete er keine Positionen auf Märkten, die diese Version nicht unterstützte. Das sind zwei unterschiedliche technische Erfolge: die richtige Abrechnung und der richtige Verzicht auf eine Transaktion. Keiner davon belegt die Rentabilität einer Strategie. Dieser Leitfaden bietet keinen Livehandel, veröffentlicht keine Handelssignale und verspricht keine Renditen.

Das künftige Produkt soll sich auch dann nützlich machen, wenn eine Strategie scheitert. Lautet das Ergebnis „Im Chart sah es gut aus, nach Kosten verliert die Regel aber Geld“, hat der Versuch seinen Zweck erfüllt: Wir konnten eine Idee verwerfen, ohne echtes Geld zu verlieren. Daher wollen wir Fortschritt auch nicht allein an der Zahl neuer Indikatoren, Automatisierungen oder Transaktionen messen.

Wir unterscheiden drei Dinge: Eine **Beobachtung** beschreibt, was geschehen ist; ein **Test** überprüft eine Erklärung; und eine **Schlussfolgerung** hält fest, was der Test tatsächlich klären konnte. Eine gute Geschichte ersetzt keinen Test. Ein technisch erfolgreicher Test ersetzt keinen Handelsvorteil. In diesem Journal geht es um Fragen und Maßstäbe für Belege. Ausführungslogik, Parameter und eigene Forschungsunterlagen bleiben privat.

<a name="chapter-02"></a>

## 2. Was wir beobachten

![Abbildung 2: Was wir beobachten](figure-02-markets.svg)

*Abbildung 2. Was wir beobachten.*

| Bereich | Was wir verstehen wollen | Unser heutiger Umgang damit |
|---|---|---|
| Krypto | Wie sich Bewegungen entwickeln, wie sich die Liquidität unterscheidet und wie viel nach der ersten Reaktion übrig bleibt | Derzeitiger Schwerpunkt des Simulationsprototyps |
| Devisenhandel (FX) | Wie Handelszeiten, gemeinsame Informationen und die Berichtswährung Vergleiche beeinflussen | Künftiges Forschungsfeld |
| Energie | Wie Wetter, Nachfrage und Angebotsengpässe die Preise von Strom, Erdgas und Öl beeinflussen | Beobachtung und Fragen für künftige Tests |
| Emissionen, Metalle, Fracht und Wasser | Was die jeweiligen Reihen messen und wann sie helfen, einen anderen Markt zu erklären | Beobachtung; ein veröffentlichter Wert ist nicht unbedingt handelbar |

### Krypto: Ähnliche Charts bedeuten keine identischen Märkte

Wenn sich ein bedeutender Kryptowert bewegt, können viele andere fast zeitgleich reagieren. Uns interessiert nicht, wie viele Kurven sich ähneln. Wir wollen eine gemeinsame Bewegung davon unterscheiden, dass ein Markt einem anderen tatsächlich vorausläuft. Bei einem kleineren Vermögenswert kann die prozentuale Bewegung größer und die Liquidität dennoch geringer sein. Hat eine einzige kleine Transaktion den letzten Kurs aktualisiert, kann der Chart eine Gelegenheit suggerieren, die ein größerer Auftrag nicht nutzen könnte.

Ferner betrachten wir, **in welcher Währung wir das Ergebnis messen**. Ein Vermögenswert kann in polnischen Złoty steigen, während er gegenüber dem Vermögenswert fällt, mit dem er gekauft wurde. Geht es um die Frage „Wie viel ist meine Position jetzt in PLN wert?“, ist der Wert in Złoty entscheidend. Lautet sie „Habe ich durch den Tausch mehr Einheiten der Ausgangswährung als vorher?“, kommt es auf das gehandelte Paar an. Zwei unterschiedliche Antworten können beide richtig sein.

### Devisen: Bewegt sich die Währung oder ändern sich die Bedingungen?

Zwei Währungspaare können ähnlich reagieren, weil sie eine gemeinsame Währung haben oder weil beide Märkte dieselbe makroökonomische Nachricht erhalten haben. Das wollen wir von einer Situation unterscheiden, in der eine Beobachtung des ersten Marktes hilft, eine spätere Bewegung des zweiten vorherzusehen. Dafür brauchen wir vergleichbare Zeiträume, einen klaren Beginn und eine Prüfung dessen, was bereits bekannt war.

Ein Referenzkurs ist für die Portfoliobewertung nützlich, entspricht aber nicht einem Kauf- oder Verkaufsangebot zum Entscheidungszeitpunkt. Einen Einstieg am Morgen kann man nicht mit einem später veröffentlichten Kurs bewerten und so tun, als hätte das System diesen früher gekannt. In unseren Berichten sollen Wechselkurse für die Buchführung und Marktdaten zur Rekonstruktion einer Entscheidung klar getrennt sein. Die polnische Nationalbank beschreibt ihren [Veröffentlichungsplan für Wechselkurse](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/).

### Energie: Die physische Welt steckt im Preis

Der Strompreis für einen bestimmten Liefertag kann von der erwarteten Nachfrage, der verfügbaren Erzeugung, dem Wetter und den Übertragungskapazitäten abhängen. Er ist nicht bloß eine weitere Kerze, die sich neben einen Kryptochart stellen lässt. Bei Daten des Vortagesmarkts unterscheiden wir den Liefertag vom Zeitpunkt, an dem das Auktionsergebnis veröffentlicht wurde. „Was konnte das System vor der Auktion wissen?“ ist nicht dasselbe wie „Wie war das Wetter tatsächlich?“. [ENTSO-E](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/) beschreibt die europäische Kopplung der Vortagesmärkte.

Bei Öl und Erdgas unterscheiden wir einen Nachrichtenschock von einer bestätigten Angebotsbeschränkung. Eine Hypothese lautet, dass eine Bewegung eher anhält, solange das physische Problem besteht. Weshalb das womöglich trotzdem nicht hilft: Wenn der Engpass öffentlich bestätigt wird, kann der Markt die erwartete Größenordnung bereits eingepreist haben. Beides kann zutreffen. Ähnliche Ereignisse zu vergleichen hilft uns festzustellen, ob nach der Bestätigung regelmäßig noch ein Teil der Bewegung übrig bleibt.

### Weniger beachtete Märkte: Ein Index informiert, er erteilt aber keinen Auftrag

Ein Frachtindex gibt Aufschluss über Transportkosten in einem bestimmten Segment. Er ist kein einheitlicher Preis für jede Ladung und Route. Ein Wasserindex beschreibt einen definierten Teil eines Marktes, keinen universellen Wasserpreis. Ein Rohstoffkontrakt, ein Index und ein börsennotiertes Produkt mit Engagement in demselben Rohstoff können unterschiedliche Preise haben und sich unterschiedlich entwickeln. Eine Abweichung ist nicht automatisch ein Datenfehler. Zuerst klären wir, was die jeweilige Reihe misst.

Folgt eine Reihe den Börsensitzungen und wird eine andere nur wöchentlich aktualisiert, schafft die Fortschreibung der letzten Beobachtung keine neuen Daten. Wechselt der Kontraktmonat, ist zu klären, ob derselbe Kontrakt oder eine nach einer offenen Regel verknüpfte Reihe verglichen wird. Solche Reihen helfen, bessere Fragen zu stellen. Sie belegen keinen Gewinn aus einer Position, die nie nachgebildet wurde.

### Wie diese Übersicht zu lesen ist

Das ist eine Übersicht über Forschungsinteressen, kein Katalog fertiger Funktionen. Dass uns ein Markt interessiert, bedeutet nicht, dass die Datenqualität ausreicht, dass Aufträge möglich sind oder dass wir einen Handelsvorteil gefunden haben. Wir prüfen diese Punkte getrennt. Manchmal ist ein Markt gerade deshalb interessant, weil er Bewegungen anderswo erklärt, selbst wenn wir dort nie eine Transaktion simulieren.

<a name="chapter-03"></a>

## 3. Was zum Entscheidungszeitpunkt bekannt war

![Abbildung 3: Was zum Entscheidungszeitpunkt bekannt war](figure-03-clock.svg)

*09:10 ist der fiktive Einstieg. Der Anstieg auf 108 fand davor statt.*

Ein einzelner Chart kann mehrere Zeitpunkte verbergen. Der erste ist das Ereignis selbst. Der zweite ist der Moment, in dem die Information öffentlich wurde. Der dritte ist der Zeitpunkt eines tatsächlich nutzbaren Kurses. Wenn eine Datenquelle verzögert veröffentlicht oder Zahlen im Nachhinein ändert, müssen wir außerdem zwischen der damals verfügbaren Fassung und der später sichtbaren unterscheiden.

**Fiktives Beispiel:** Markt A beginnt um 09:00 Uhr zu steigen. Die öffentliche Nachricht erscheint um 09:04 Uhr. Das erste nutzbare Angebot auf Markt B liegt um 09:10 Uhr vor. Bis dahin ist B bereits von 100 auf 108 gestiegen, um 09:30 Uhr liegt er bei 109. Wenn wir eine Entscheidung nach der Nachricht untersuchen, gehört die Bewegung von 100 auf 108 nicht zu unserem Ergebnis. Gegenüber dem verfügbaren Einstieg steigt der Preis nur um 1, vor Kosten also rund 0,93 %. Liegt das tatsächliche Verkaufsangebot für unseren Kauf noch höher, bleibt weniger übrig.

Das macht die Bewegung von A nicht bedeutungslos. Sie kann jemandem mit einer anderen Regel, einer schnelleren Quelle oder einem anderen Instrument helfen. Wir dürfen aber keinen früheren, besseren Einstieg übernehmen und dessen Ergebnis einer späteren Entscheidung gutschreiben.

Auch Kerzencharts haben ihre Tücken. Hoch und Tief derselben Kerze sagen nicht zwingend, welcher Wert zuerst erreicht wurde. Wenn das Berühren beider Marken gegensätzliche Ergebnisse ausgelöst haben könnte, dürfen wir nicht ohne Begründung die günstige Reihenfolge auswählen. Genauere Daten können das klären. Fehlen sie, sind eine Ergebnisspanne oder die Kennzeichnung der Position als ungeklärt ehrlichere Antworten.

**Zum Nachrechnen:** Das letzte Geschäft in B lag bei 108, aber das erste verfügbare Verkaufsangebot, zu dem man kaufen konnte, lag bei 108,50. Um 09:30 Uhr wäre ein Ausstieg zu 108,70 möglich gewesen, nicht zu 109. Was bleibt? Nur 0,20 je Einheit vor Gebühren, nicht 1,00. Betragen die Gebühren für Ein- und Ausstieg zusammen 0,25 je Einheit, ist die Position im Minus. Das ist der Unterschied zwischen einem Blick auf den Chart und der Modellierung eines ausführbaren Ergebnisses.

Das Wetter liefert ein weiteres Beispiel. Um eine Entscheidung vor einer Stromauktion zu beurteilen, vergleichen wir die damals bekannte Prognose mit dem späteren Preis. Die gemessene Erzeugung oder eine bessere Vorhersage des folgenden Tages darf die damalige Prognose nicht ersetzen. Was tatsächlich geschah, kann das Ergebnis erklären. Es darf nicht in die Vergangenheit verlegt und als Vorwissen ausgegeben werden.

<a name="chapter-04"></a>

## 4. Eilt ein Markt einem anderen voraus?

![Abbildung 4: Eilt ein Markt einem anderen voraus?](figure-04-lead-lag.svg)

*① Gemeinsame Ursache. ② A läuft B voraus: eine eigene Hypothese, die geprüft werden muss.*

Eine ähnliche Richtung belegt nicht, dass Markt A Markt B antreibt. Zwei Preise können gemeinsam steigen, weil sich Erwartungen verändert haben, sich die Risikobereitschaft verschoben hat oder beide Märkte dieselbe Nachricht erhalten haben. Sie können sich auch nur in einem bestimmten Zeitraum gemeinsam bewegen. Das Verhältnis kann sich umkehren, wenn die Liquidität wechselt oder andere Informationen wichtiger werden.

Mit **Vorlauf** meinen wir hier eine praktische Frage: Können wir, nachdem wir A beobachtet haben, in B eine noch nicht erfolgte Bewegung erkennen, die zu einem realistischen Preis zugänglich wäre? Ein früherer Zeitstempel in A reicht dafür nicht. Wird auf einem Markt am Wochenende gehandelt, während der andere am Montag öffnet, kann der Vorsprung lediglich eine Folge unterschiedlicher Handelszeiten sein.

Richtung und Proportionalität sind ebenfalls verschieden. „A ist um 1 % gestiegen und B um 2 %“ begründet kein festes Verhältnis von zwei zu eins. Wir müssten prüfen, ob es bei kleineren und größeren Bewegungen, bei Rückgängen, in ruhigen Sitzungen und bei verschiedenen Nachrichten wiederkehrt. Eine Beziehung, die nur in einer bestimmten Situation auftritt, kann interessant sein. Sie ist aber keine allgemeingültige Regel.

Ein nützlicher Maßstab ist das, was sich allein aus B schlussfolgern lässt. Schneiden beide Varianten ähnlich ab, kann die Zusatzinformation beeindruckend klingen, ohne praktisch etwas beizutragen. Verschwindet der Unterschied nach Berücksichtigung von Verzögerungen und Kosten, beantwortet das die Frage nach ihrem Nutzen für den Handel.

**Zum Nachdenken:** In sechs Fällen bewegt sich A zuerst. In vier Fällen erhalten beide Märkte dieselbe Nachricht, während B geschlossen ist. In zwei Fällen ist B bereits offen. Welche Fälle bieten einen besseren Ausgangspunkt, um einen Vorlauf zu untersuchen? Die beiden mit offenem Markt, aber sie reichen nicht für eine starke Behauptung. Die übrigen vier können uns viel über unterschiedliche Handelszeiten beibringen. Sie müssen nicht entfallen; sie müssen richtig eingeordnet werden.

Dieselbe Forschungsmethode kann von Krypto auf Devisen und Energie übertragen werden: auf die Zeitpunkte achten, mit einer einfachen Alternative vergleichen, Kosten einrechnen und nach einem Gegenbeispiel suchen. Daraus folgt nicht, dass sich konkrete Handelsregeln genauso übertragen lassen. Ein Vorteil an einer Stelle begründet nicht, dieselbe Entscheidung überall zu treffen.

<a name="chapter-05"></a>

## 5. Was nach den Kosten übrig bleibt

![Abbildung 5: Was nach den Kosten übrig bleibt](figure-05-after-costs.svg)

*Kursbewegung im Chart → Unterschied der ausführbaren Preise → Ergebnis nach Gebühren. Fiktive Daten.*

Im Chart fällt vor allem die Kursänderung auf. Das Ergebnis hängt auch vom Abstand zwischen Geld- und Briefkurs, von Gebühren und von der Auftragsgröße ab. Der **Spread** ist die Differenz zwischen dem besten Kauf- und dem besten Verkaufsangebot. **Slippage** bezeichnet den Unterschied zwischen erwartetem Ausführungskurs und dem unter den jeweiligen Bedingungen verfügbaren oder erzielten Kurs. **Liquidität** bedeutet nicht nur, dass jemand handelt, sondern auch, welche Menge sich kaufen oder verkaufen lässt, ohne den Preis wesentlich zu bewegen.

**Fiktives Beispiel in PLN:** Der Chart legt einen Kauf bei 100 und einen Verkauf bei 102 nahe. Die ausführbaren Angebote bedeuten einen Kauf zu 100,60 und einen Verkauf zu 101,40. Aus zwei Złoty werden achtzig Groszy. Liegen die Gebühren insgesamt bei neunzig Groszy, beträgt das Ergebnis **−0,10 PLN**, obwohl der Chart gestiegen ist. Der Unterschied zwischen den Chartkursen und den verfügbaren Angeboten steckt bereits in den modellierten Ausführungspreisen. Wir ziehen ihn nicht noch einmal als separaten Kostenposten ab.

| Was wir messen | Fiktiver Wert | Was die Zahl aussagt |
|---|---:|---|
| Differenz zwischen den Chartkursen | +2,00 PLN | Referenzbewegung, kein Handelsergebnis |
| Differenz zwischen ausführbarem Verkauf und Kauf | +0,80 PLN | Ergebnis vor Gebühren |
| Gebühren insgesamt | −0,90 PLN | Kosten aus Kauf und Verkauf |
| Ergebnis nach Gebühren | **−0,10 PLN** | Was nach der Abrechnung im Modell verbleibt |

Ein einfaches Beispiel lässt manche Kosten aus. Bei einem Instrument mit Finanzierungsbedarf können die Kosten von der Haltedauer abhängen. Beim Wechsel des Kontraktmonats ist die Marktbewegung von der Wirkung des Kontraktwechsels zu trennen. Wenn wir Ergebnisse in PLN ausweisen, aber in einer anderen Währung handeln, kann sich die Rendite der Position von ihrer Wertveränderung in PLN unterscheiden. Was für einen Test relevant ist, sollte separat ausgewiesen werden.

Wichtig sind auch vergleichbare Größenordnungen. Der Gewinn einer einzelnen Transaktion gleicht einen Verlust des gesamten Portfolios nicht automatisch aus. Eine feste Gebühr kann bei einem großen Kauf gering und bei einem kleinen bedeutend sein. Ein größerer Auftrag wiederum kann zu einem schlechteren Preis ausgeführt werden. „Eine größere Position bringt denselben Prozentsatz“ und „mehr Transaktionen bedeuten proportional mehr Gewinn“ sind Annahmen, keine Ergebnisse.

Ein Modell kann Gebühren bis auf den Grosz genau abziehen. Die größere Unsicherheit kann jedoch darin liegen, ob die geplante Menge zum vorgesehenen Einstiegskurs ausführbar war. Kennen wir nur den zuletzt gehandelten Kurs, sollten wir zeigen, was eine schlechtere Ausführung am Ergebnis ändert, oder klar sagen, dass die Daten keine Antwort zulassen. Mehr Dezimalstellen machen einen angenommenen Einstieg nicht verlässlicher.

**Zum Nachrechnen:** Eine Strategie gewinnt achtmal je 1 PLN und verliert zweimal je 5 PLN. Bedeutet eine Trefferquote von 80 % einen Gewinn? Nein: 8 PLN Gewinn minus 10 PLN Verlust ergeben **−2 PLN** vor Gebühren. Neben der Trefferquote gehören in einen Bericht die Größen von Gewinnen und Verlusten sowie die Rückgänge während des Verlaufs.

<a name="chapter-06"></a>

## 6. Wann Abwarten sinnvoll ist

![Abbildung 6: Wann Abwarten sinnvoll ist](figure-06-no-trade.svg)

*Abbildung 6. Wann Abwarten sinnvoll ist.*

Ohne Position zu bleiben ist ein Ergebnis, aber es bedeutet nicht immer dasselbe. Hat das System gültige Daten, aus denen sich kein Einstieg rechtfertigen lässt, hat es sich bewusst zurückgehalten. Gibt es keinen aktuellen Kurs, fehlen Daten. Wird ein Markt nicht unterstützt oder schlägt eine technische Prüfung fehl, wird die Ausführung blockiert. Für das Portfolio können diese Fälle kurzfristig gleich aussehen. Für das, was wir daraus lernen, sind sie verschieden.

| Was passiert ist | Was „kein Handel“ bedeutet |
|---|---|
| Informationen lagen vor, rechtfertigten aber keinen Einstieg | Bewusste Entscheidung, draußen zu bleiben |
| Ein aktueller Kurs oder wesentliche Informationen fehlten | Gelegenheit nicht beurteilt; unzureichende Daten |
| Instrument nicht unterstützt oder Prüfung fehlgeschlagen | Technische Sperre, kein Marktsignal |
| Ein versuchter Einstieg wurde zu keinem verfügbaren Preis ausgeführt | Keine Ausführung; wir zählen keine erfundene Transaktion |

Wenn wir eine Regel zum Auslassen von Einstiegen bewerten, schauen wir nicht nur auf vermiedene Verluste. Wir zählen auch verpasste Gewinne. Vermeidet die Regel einen Verlust von 8 PLN, lässt aber zugleich drei Gewinne von je 4 PLN aus, sinkt das Ergebnis in diesem vereinfachten Beispiel um 4 PLN. Das macht die Regel nicht automatisch wertlos. Sie könnte in besonders schwierigen Bedingungen das Risiko reduziert haben. Dieser Effekt ist so zu beschreiben und nicht mit besserer Rendite gleichzusetzen.

Drei getrennte Vergleiche sind hilfreich: in Liquidität bleiben, dasselbe Vorgehen ohne zusätzlichen Filter und ein einfacher Maßstab für denselben Markt. Liquidität zeigt, ob Handeln überhaupt etwas beigetragen hat. Die ungefilterte Version zeigt, ob der Filter den Prozess verbessert. Eine einfache Vergleichsvariante zeigt, ob die Komplexität gegenüber einer naheliegenden Alternative etwas leistet. Alle Vergleiche brauchen übereinstimmende Zeitfenster, vergleichbare Risiken und eine einheitliche Behandlung der Kosten.

Bei einer offenen Position ändert sich die Frage. Beim Einstieg fragen wir, ob sich die Gelegenheit begründen lässt. Danach fragen wir, ob der ursprüngliche Grund noch gilt. Das ist ein Forschungsfeld, keine Behauptung, dass die Funktion schon eingebaut ist. Insbesondere sollte „Das erholt sich wieder“ nicht allein davon abhängen, wie viel die Position bereits verloren hat. Um das Management offener Positionen zu untersuchen, brauchen wir neue, zum jeweiligen Zeitpunkt verfügbare Informationen und eine klare Trennung zwischen einer Entscheidung des Systems und dem vorab festgelegten Ende des Tests.

<a name="chapter-07"></a>

## 7. Wie wir ein interessantes Ergebnis von einem Beleg unterscheiden

![Abbildung 7: Wie wir ein interessantes Ergebnis von einem Beleg unterscheiden](figure-07-evidence.svg)

*Abbildung 7. Wie wir ein interessantes Ergebnis von einem Beleg unterscheiden.*

Zuerst stellen wir eine Frage, deren Annahme sich widerlegen lässt. „Markt A hilft manchmal“ hat keine klare Grenze. „In vergleichbaren Ereignissen verbessert die Information aus A das Ergebnis nach Kosten gegenüber demselben Verfahren ohne A“ ist eine Aussage, die im Test scheitern kann. Wir müssen noch vorher entscheiden, was ein vergleichbares Ereignis ist und was als Verbesserung zählt. Dieses Journal erläutert das Prinzip, ohne private Kriterien zu veröffentlichen.

Danach trennen wir den Zeitraum, in dem die Idee entstand, von dem Zeitraum, in dem sie beurteilt wird. Sobald wir ein Ergebnis sehen und die Regel danach anpassen, sind diese Daten nicht mehr neu. Wir können weiter daraus lernen, aber sie eignen sich nicht mehr als unabhängige Prüfung. Das Problem wächst, wenn wir viele Varianten ausprobieren und nur über die beste berichten. [Bailey und Mitautoren](https://escholarship.org/uc/item/4w1110bb) diskutieren die Überanpassung bei historischen Tests.

Auch die Unabhängigkeit der Beobachtungen ist wichtig. Fünf aufeinanderfolgende Bewegungen rund um dieselbe Nachricht müssen keine fünf unabhängigen Belege sein. Zehn Vermögenswerte, die auf dieselbe Schlagzeile reagieren, sagen unter Umständen viel über dieses Ereignis aus und wenig darüber, ob die Beziehung im nächsten Monat wieder auftaucht. Ein längerer Bericht löst das nicht. Nötig sind andere Ereignisse, weitere Zeiträume und deutliche Grenzen für die Schlussfolgerungen.

Wir prüfen auch, was unter veränderten Annahmen passiert. Hält das Ergebnis einer schlechteren Ausführung stand? Hängt es von einem einzelnen außergewöhnlichen Tag ab? Steht dahinter ein Markt, der im gesamten Testzeitraum gestiegen ist? Machen wenige schlechte Fälle viele kleine Gewinne zunichte? Eine Sensitivitätsanalyse soll herausfinden, wann eine Idee nicht mehr funktioniert. Es geht nicht um die schönste Tabelle.

Ein negatives oder unklares Ergebnis lässt unterschiedliche ehrliche Berichte zu. „In dieser Stichprobe hat diese Variante nach Kosten verloren“ ist genauer als „Wir haben nicht genügend Daten“. Beides unterscheidet sich von „Der Test ließ sich aus technischen Gründen nicht ausführen“. Nichts davon beweist automatisch, dass eine Idee unmöglich ist oder nach ein paar Anpassungen bestimmt funktionieren wird. Wir halten fest, was die Belege klären und was nicht.

### Was uns weniger überzeugt und was uns mehr überzeugt

Eine profitable Transaktion, ein Screenshot einer guten Woche, eine hohe Trefferquote ohne Gewinn- und Verlustgrößen oder ein starkes Ergebnis auf denselben Daten, mit denen die Regel erstellt wurde, überzeugen uns wenig. Überzeugender sind Ergebnisse mit vorab nachvollziehbarem Vergleich, einsehbaren Fehlschlägen und Bestätigung auf neuen Daten nach realistischen Kosten. Selbst dann können sich die Bedingungen ändern.

<a name="chapter-08"></a>

## 8. Drei öffentliche Fallbeispiele

![Abbildung 8: Drei öffentliche Fallbeispiele](figure-08-cases.svg)

*Abbildung 8. Drei öffentliche Fallbeispiele. Fiktives Beispiel.*

Alle folgenden Zahlen sind fiktiv. Es handelt sich nicht um Auszüge aus dem privaten NUMFECT-Journal, Strategieeinstellungen oder Anweisungen zum Platzieren eines Auftrags.

### A. Krypto am Wochenende, Öl am Montag

Am Samstag erscheint eine wichtige Information. Der Kryptomarkt ist offen und fällt. Am Montag eröffnet der Ölmarkt über dem Freitags-Schlusskurs. In einem gemeinsamen Chart ist es leicht zu sagen, Krypto habe Öl „vorausgeeilt“. Beide Bewegungen könnten aber aus derselben Nachricht stammen. Wir sahen Krypto zuerst reagieren, weil dort gehandelt wurde. Die Ölpreise dieses Beispiels waren am Wochenende nicht verfügbar.

**Frage für einen Test:** Liefert die Kryptobewegung vom Wochenende nach der Montagseröffnung mehr Information als die öffentliche Nachricht und die Eröffnungslücke selbst? Wenn der größte Teil der Ölbewegung zwischen Freitag und Montag lag, darf er keinem am Montag eröffneten Geschäft zugerechnet werden. Verglichen wird nur, was nach dem ersten ausführbaren Preis übrig blieb.

**Was dagegen sprechen könnte:** Wenn wir gemeinsame Informationen und Handelskosten einbeziehen, verbessert die Kryptobeobachtung das Ergebnis nicht. Der Chart kann dennoch auffällig sein, ohne einen Vorteil zu belegen. Tagesdaten wie die [EIA-Reihe zum Brent-Kassapreis](https://www.eia.gov/dnav/pet/hist/rbrteD.htm) geben Kontext, bestimmen aber nicht den Ausführungspreis eines bestimmten Instruments.

### B. Günstigerer Strom am Samstag trotz schwachen Winds

Nehmen wir an, der durchschnittliche Strompreis liege für die Lieferung am Freitag bei 400 PLN/MWh und am Samstag bei 240 PLN/MWh. Jemand vermutet, der Wind habe sicher aufgefrischt. In diesem Beispiel bleibt die Windprognose schwach, aber die erwartete Nachfrage sinkt am Wochenende. Eine andere Person bemerkt niedrigere Preise im Nachbargebiet und erklärt diese zur Ursache. Das mag richtig sein, doch die zwei Durchschnittspreise zeigen es nicht.

**Frage für einen Test:** Kann bei ähnlichen Wind- und Solarprognosen eine Veränderung der erwarteten Nachfrage den Preisunterschied erklären? Trennen wir die vor der Auktion verfügbaren Prognosen, Informationen über umliegende Märkte und die tatsächlichen Daten des Liefertages. Halten wir Preise verschiedener Gebiete auseinander: Ein Zusammenhang macht daraus weder identische Produkte noch eine gemeinsame Ursache aller Bewegungen.

**Was dagegen sprechen könnte:** Nach Aufnahme anderer Änderungen verschwindet der Wochenendeffekt, oder ähnliche Vorhersagen führen in späteren Sitzungen zu unterschiedlichen Ergebnissen. Ein überzeugender Samstag begründet keine Regel. Die Untersuchung kann selbst dann nützlich sein, wenn wir Strom nur beobachten und nie ein Geschäft darin simulieren.

### C. Ein Filter, der Verluste vermeidet und Gewinne auslässt

Stellen wir uns zwanzig fiktive Gelegenheiten vor. Ohne Extraregel steht nach Kosten ein Plus von 12 PLN. Mit Filter entfallen acht Positionen, darunter einige Verlustpositionen. Die vermiedenen Verluste betragen 9 PLN, die verpassten Gewinne aber 14 PLN. Die gefilterte Variante schließt bei +7 PLN. Eine Präsentation könnte wahrheitsgemäß behaupten, „der Filter hat mehrere Verluste vermieden“, und trotzdem irreführen, wenn sie die andere Hälfte auslässt.

**Frage für einen Test:** Verbessert der Filter, was wir tatsächlich verbessern wollten? Beim Gewinn lautet die Antwort in diesem Beispiel nein. Wenn wir einen kleineren maximalen Rückgang des Portfolios wollten, genügt das Endergebnis nicht. Wir brauchen den Verlauf des Portfoliowerts und einen Risikovergleich.

**Was dagegen sprechen könnte:** Der Filter ist nicht besser als das Auslassen derselben Anzahl von Positionen unter ähnlichen Bedingungen, oder seine Wirkung verschwindet bei Wiederholung in einem anderen Zeitraum. Das liefert keinen Nachweis dafür, dass die Auswahlregel etwas über weniger Handelsaktivität hinaus beiträgt.

### Eine gemeinsame Frage für alle drei Fälle

Schreiben Sie zu jedem Fall zwei Sätze: „Was wusste ich vor der Entscheidung?“ und „Was habe ich erst danach erfahren?“. Wenn der zweite Satz verändert, was das System nach Ihrer Darstellung schon vorher wusste, muss der Test berichtigt werden. Fragen Sie dann nach dem Ergebnis, wenn Sie nichts getan oder eine einfachere Entscheidung getroffen hätten. Diese drei Fragen beschreiben die Arbeit besser als der Endprozentsatz allein.

<a name="chapter-09"></a>

## 9. Was Sie in unseren Berichten sehen werden

![Abbildung 9: Was Sie in unseren Berichten sehen werden](figure-09-report.svg)

*Abbildung 9. Was Sie in unseren Berichten sehen werden.*

Eine öffentliche Notiz sollte auch ohne Kenntnis des Codes verständlich sein. Sie soll fünf Fragen beantworten:

1. **Was haben wir getestet?** Eine konkrete Frage, kein pauschales Vorteilsversprechen.
2. **Was haben wir dafür verwendet?** Simulierte oder historische Daten oder öffentliche Beobachtungen; falls relevant auch Zeitraum und Kostenarten.
3. **Womit haben wir verglichen?** Mit Liquidität, einer einfacheren Variante oder einem anderen geeigneten Vergleichsmaßstab.
4. **Was ist passiert, und wo hat es nicht funktioniert?** Einschließlich negativer oder nicht eindeutiger Ergebnisse.
5. **Was beweist das nicht?** Technische Ausführung, Forschungsergebnis und Rentabilität im echten Markt sind getrennte Aussagen.

Eine öffentliche Notiz könnte lauten: „Wir haben geprüft, ob eine zusätzliche Quelle eine nachgebildete Entscheidung verbessert. Nach Berücksichtigung der Verzögerung bis zur Verfügbarkeit der Information hielt der Effekt den Kosten nicht stand. Das Ergebnis gilt für diese Stichprobe und beantwortet die Frage für andere Zeiträume nicht.“ Das wirkt weniger spektakulär als „Wir haben einen Vorteil gefunden“, sagt den Lesern dafür aber, woran sie sind.

Wir werden keine Schlagzeilenzahl aus einem Ergebnis zusammensetzen, das niemand gemessen hat. Ein einminütiger profitabler Test mit synthetischen Preisen bleibt ein einzelner Test. Ihn mit der Zahl der Minuten pro Tag zu multiplizieren beantwortet eine Rechenfrage, aber nicht die Frage, was an einem Tag passiert. Handelbare Gelegenheiten, Kosten und Verluste müssen getrennt gemessen werden. Hypothetische Zahlen werden nicht zu einem Werbeversprechen.

Die Grenze der Veröffentlichung ist klar: Wir teilen Fragen, unsere Bewertung von Belegen und sorgfältig beschriebene Ergebnisse, sofern sie freigegeben werden können. Wir teilen keinen Quellcode, keine privaten Dateien, keine Entscheidungsschwellen oder Einstellungen, keine Portfoliokonfigurationen oder Ausführungsprotokolle, keine Zugangsdaten und keine Links zur privaten Infrastruktur. Was wir testen, soll nachvollziehbar sein, ohne dass wir eine Bauanleitung für das System weitergeben.

Derzeit liegt der wichtigste Nutzen für künftige Nutzer darin, eine Entscheidung prüfen zu können, ohne ein Konto für den realen Handel zu eröffnen. Für das Projekt ist der Vorteil ebenfalls konkret: Wir können schwache Ideen schneller verwerfen und mehr Zeit auf Experimente verwenden, die etwas erklären. Das ist auch dann Fortschritt, wenn die wichtigste Erkenntnis der Woche lautet: „Wir wissen es noch nicht.“

<a name="chapter-10"></a>

## 10. Glossar und Quellen

![Abbildung 10: Glossar und Quellen](figure-10-glossary.svg)

*Abbildung 10. Glossar und Quellen.*

| Begriff | Einfache Bedeutung |
|---|---|
| Simulierter Handel | Simulation mit virtuellem Kapital, ohne echte Orders und ohne echtes Geld |
| Kursangebot | Verfügbares Kauf- oder Verkaufsangebot, nicht zwingend der letzte gehandelte Kurs |
| Spread | Abstand zwischen Geld- und Briefkurs |
| Slippage | Unterschied zwischen erwartetem und erzieltem Ausführungspreis |
| Vergleichsmaßstab | Alternative, an der wir ein Ergebnis messen, etwa in Liquidität bleiben |
| Drawdown | Wie weit der Portfoliowert von einem früheren Höchststand gefallen ist |
| Vorlauf | Ob eine Beobachtung auf einem Markt hilft, eine spätere Bewegung auf einem anderen zu beurteilen |
| Unabhängiger Test | Bewertung mit Daten, die bei der Wahl der Regel nicht benutzt wurden |
| Referenzpreis | Ein Wert zur Beobachtung oder Bewertung, der nicht unbedingt ausführbar ist |

**Zum Weiterlesen:** [ENTSO-E: europäischer Vortagesmarkt](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/), [EIA: tägliche Beobachtungen des Brent-Kassapreises](https://www.eia.gov/dnav/pet/hist/rbrteD.htm), [Polnische Nationalbank: Veröffentlichungszeiten der Wechselkurse](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/) und [Bailey und Mitautoren: Überanpassung historischer Handelstests](https://escholarship.org/uc/item/4w1110bb). Das sind Informationsquellen, keine Liste privater Datenanbieter oder aktiver Integrationen.

Ein gutes System sollte „Warum?“ und „Was weiß ich nicht?“ beantworten können. NUMFECT entsteht, damit beide Antworten neben dem Ergebnis sichtbar sind.

[NUMFECT auf X](https://x.com/NUMFECT)

# NUMFECT | Che cosa ha già scontato il mercato?

[English](README.md) · [Polski](README.pl.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Italiano** · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**Anche non prendere posizione è una posizione.**

NUMFECT è un prototipo per mettere alla prova le decisioni senza rischiare denaro reale. Questa guida pubblica spiega che cosa osserviamo nelle criptovalute, nel mercato valutario e nei mercati meno seguiti, che cosa consideriamo una prova e perché confrontiamo l'apertura di una posizione con la scelta di restare fuori. Tutti gli esempi numerici sono fittizi. La guida non contiene codice sorgente, regole di esecuzione o risultati di test privati.

**Tempo di lettura: circa 30 minuti, inclusi esempi e brevi esercizi.**

### Indice

1. [Che cosa stiamo costruendo e a che punto siamo](#chapter-01)
2. [Che cosa osserviamo](#chapter-02)
3. [Che cosa si sapeva al momento della decisione](#chapter-03)
4. [Un mercato anticipa davvero l'altro?](#chapter-04)
5. [Che cosa rimane dopo i costi](#chapter-05)
6. [Quando ha senso restare fuori](#chapter-06)
7. [Come distinguiamo un risultato interessante da una prova](#chapter-07)
8. [Tre casi di studio pubblici](#chapter-08)
9. [Che cosa troverai nei nostri rapporti](#chapter-09)
10. [Glossario e fonti](#chapter-10)

<a name="chapter-01"></a>

## 1. Che cosa stiamo costruendo e a che punto siamo

![Illustrazione 1: Che cosa stiamo costruendo e a che punto siamo](figure-01-prototype.svg)

*Illustrazione 1. Che cosa stiamo costruendo e a che punto siamo.*

Immagina di aprire un grafico la sera. Vedi dove il prezzo è sceso, dove è rimbalzato e dove «bastava comprare». È una descrizione fedele del grafico, non della decisione. Al mattino non sapevi che cosa sarebbe successo. Quando hai notato il movimento, il mercato poteva avere già scontato gran parte dell'informazione. Il prezzo sullo schermo poteva essere migliore di quello a cui avresti davvero comprato. E se fossi entrato, non avresti saputo con certezza se aspettare o uscire.

NUMFECT vuole riportarci a quel momento. Vogliamo vedere quali informazioni erano disponibili, quale decisione giustificavano, che cosa poteva impedire l'esecuzione e che cosa sarebbe rimasto al netto dei costi. Chi lo usa dovrebbe distinguere tra «il sistema ha individuato una possibile opportunità», «il simulatore ha aperto una posizione» e «la posizione ha generato un guadagno». È facile confondere queste tre affermazioni.

Per ora partiamo dalle criptovalute in **paper trading**, cioè in simulazione con denaro virtuale. Il prototipo ha completato un ciclo controllato di acquisto, vendita e contabilizzazione delle commissioni. In un altro test non ha aperto posizioni su mercati che quella versione non poteva gestire. Sono due risultati tecnici diversi: contabilizzare correttamente e rifiutare correttamente un'operazione. Nessuno dei due dimostra che la strategia sia redditizia. La guida non offre operatività reale, non pubblica segnali e non promette rendimenti.

Il prodotto dovrebbe essere utile anche quando una strategia fallisce. Se la risposta è «sembrava buona sul grafico, ma la regola perde al netto dei costi», il test ha fatto il suo lavoro: ha permesso di scartare un'idea senza perdere denaro reale. Per questo non vogliamo misurare i progressi solo contando indicatori, automatismi o operazioni.

Distinguiamo tre cose: un'**osservazione** racconta che cosa è successo; un **test** verifica una spiegazione; una **conclusione** chiarisce che cosa il test ha davvero stabilito. Un bel racconto non sostituisce un test e un test tecnicamente riuscito non dimostra un vantaggio operativo. Questo quaderno parla di domande e criteri di prova. La logica di esecuzione, i parametri e i materiali proprietari di ricerca restano privati.

<a name="chapter-02"></a>

## 2. Che cosa osserviamo

![Illustrazione 2: Che cosa osserviamo](figure-02-markets.svg)

*Illustrazione 2. Che cosa osserviamo.*

| Ambito | Che cosa vogliamo capire | Come lo trattiamo oggi |
|---|---|---|
| Criptovalute | Come si sviluppano i movimenti, come cambia la liquidità e quanto del movimento resta dopo la prima reazione | Priorità attuale del prototipo di paper trading |
| Mercato valutario (FX) | Come sessioni, informazioni comuni e valuta di rendicontazione influenzano i confronti | Direzione della ricerca futura |
| Energia | Come meteo, domanda e vincoli di offerta incidono sui prezzi di elettricità, gas naturale e petrolio | Osservazione e domande per test futuri |
| Emissioni, metalli, noli e acqua | Che cosa misurano le diverse serie e quando aiutano a spiegare un altro mercato | Osservazione; un valore pubblicato non è necessariamente un prezzo negoziabile |

### Criptovalute: grafici simili non significano mercati identici

Quando si muove una criptovaluta importante, molte altre possono reagire quasi contemporaneamente. Non ci interessa quante linee si assomigliano. Vogliamo distinguere un movimento condiviso da un caso in cui un mercato anticipa davvero l'altro. Un'attività più piccola può mostrare una variazione percentuale maggiore ma avere meno liquidità. Se una singola operazione di piccola entità ha aggiornato l'ultimo prezzo, il grafico può suggerire un'opportunità che un ordine più grande non sarebbe riuscito a cogliere.

Conta anche **in quale valuta misuriamo il risultato**. Un'attività può guadagnare in zloty polacchi e perdere valore rispetto a ciò con cui è stata comprata. Se la domanda è «quanto vale ora la mia posizione in PLN?», conta la valutazione in zloty. Se invece è «questo scambio mi ha lasciato più unità della valuta di partenza?», conta la coppia negoziata. Le risposte possono essere diverse ed entrambe corrette.

### FX: si è mossa una valuta o sono cambiate le condizioni?

Due coppie possono reagire nello stesso modo perché condividono una valuta o perché i mercati hanno ricevuto la stessa notizia macroeconomica. Vogliamo distinguere questi casi da quello in cui osservare il primo mercato aiuta a prevedere una variazione successiva nel secondo. Servono periodi allineati, un punto di partenza chiaro e una verifica di che cosa era già noto.

Un tasso di riferimento può servire per valutare il portafoglio, ma non equivale a una proposta d'acquisto o vendita disponibile al momento della decisione. Non possiamo valutare un ingresso mattutino a un cambio pubblicato più tardi fingendo che il sistema lo conoscesse già. Nei rapporti distinguiamo il cambio usato per la contabilità dai dati di mercato utilizzati per ricostruire una decisione. La Banca Nazionale di Polonia descrive il proprio [calendario di pubblicazione dei tassi di cambio](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/).

### Energia: nel prezzo c'è il mondo fisico

I prezzi elettrici per una data di consegna possono dipendere dalla domanda prevista, dalla generazione disponibile, dal meteo e dalla capacità di trasmissione. Non sono un'altra candela da affiancare al grafico delle criptovalute. Nei dati del mercato del giorno prima distinguiamo il giorno della consegna dal momento di pubblicazione del risultato dell'asta. «Che cosa poteva sapere il sistema prima dell'asta?» non significa «qual è stato davvero il meteo?». [ENTSO-E](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/) approfondisce l'accoppiamento europeo dei mercati del giorno prima.

Per petrolio e gas naturale distinguiamo lo shock della notizia da una carenza di offerta confermata. Una possibile ipotesi è che il movimento prosegua più spesso finché persiste il problema fisico. Ma al momento della conferma pubblica, il prezzo potrebbe già incorporare le aspettative sulla sua entità. Le due cose possono essere vere. È confrontando eventi simili che possiamo capire se dopo la conferma rimane regolarmente qualcosa da cogliere.

### Mercati meno seguiti: un indice informa, non piazza ordini

Un indice dei noli può raccontare i costi del trasporto in un particolare segmento. Non è un prezzo unico per ogni carico e tratta. Un indice dell'acqua descrive una parte definita del mercato, non un prezzo universale dell'acqua. Un contratto su una materia prima, un indice e un prodotto quotato che dà esposizione alla stessa materia prima possono avere prezzi e comportamenti diversi. Una differenza non significa automaticamente che il dato sia errato: per prima cosa bisogna verificare che cosa misura ogni serie.

Se una serie segue le sedute di borsa e un'altra viene aggiornata una volta a settimana, riportare in avanti l'ultima osservazione non crea nuovi dati. Quando cambia il mese di scadenza, bisogna precisare se si confronta lo stesso contratto o una serie raccordata con una regola esplicita. Queste serie aiutano a porre domande migliori, ma non dimostrano il guadagno di un'operazione mai ricostruita.

### Come leggere la mappa

Questa è una mappa degli interessi di ricerca, non un catalogo di funzioni pronte. Interessarsi a un mercato non significa avere dati di qualità sufficiente, poter piazzare ordini o avere individuato un vantaggio. Verifichiamo le tre cose separatamente. A volte il mercato interessa proprio perché aiuta a spiegare un movimento altrove, anche se non sarà mai oggetto di un'operazione simulata.

<a name="chapter-03"></a>

## 3. Che cosa si sapeva al momento della decisione

![Illustrazione 3: Che cosa si sapeva al momento della decisione](figure-03-clock.svg)

*Le 09:10 sono l’ingresso ipotetico. Il rialzo fino a 108 è avvenuto prima.*

Un solo grafico può nascondere più orologi: quello dell'evento, quello in cui l'informazione è diventata pubblica e quello della prima quotazione utilizzabile. Se i dati arrivano in ritardo o vengono rivisti dopo la prima pubblicazione, occorre anche distinguere la versione disponibile allora da quella visibile dopo.

**Esempio fittizio:** il mercato A inizia a salire alle 09:00. La notizia diventa pubblica alle 09:04. La prima quotazione utilizzabile sul mercato B arriva alle 09:10. Nel frattempo B è già passato da 100 a 108; alle 09:30 è a 109. Se il test riguarda una decisione successiva alla notizia, il tratto da 100 a 108 non è il nostro risultato. Dal punto d'ingresso disponibile, il prezzo sale solo di 1, circa lo 0,93% prima dei costi. Se la proposta a cui si può effettivamente comprare è ancora più alta, resta ancora meno.

Il movimento di A non diventa irrilevante. Potrebbe aiutare chi dispone di una regola diversa, di una fonte più rapida o di un altro strumento. Significa solo che non possiamo prendere in prestito un ingresso precedente, più favorevole, e attribuirlo a una decisione presa dopo.

Anche una candela nasconde un'insidia: conoscere massimo e minimo di una barra non dice necessariamente quale sia arrivato prima. Se toccare i due livelli avrebbe prodotto esiti opposti, non possiamo scegliere quello migliore senza giustificazione. Dati più dettagliati possono risolvere il dubbio. In loro assenza, è corretto riportare un intervallo o segnare la posizione come irrisolta.

**Prova tu:** l'ultimo scambio di B era a 108, ma la prima proposta da cui si poteva acquistare era a 108,50. Alle 09:30 si poteva uscire a 108,70, non a 109. Quanto resta? Solo 0,20 per unità prima delle commissioni, non 1,00. Se le due commissioni sommate sono 0,25 per unità, la posizione perde. È la differenza tra leggere un grafico e modellare un'esecuzione possibile.

Il meteo offre un altro esempio. Per valutare una decisione prima di un'asta elettrica, confrontiamo la previsione nota allora con il prezzo successivo. Non la sostituiamo con la produzione rilevata o una previsione migliorata e pubblicata il giorno dopo. I dati su ciò che è successo servono a spiegare il risultato; non possono essere spostati indietro nel tempo e presentati come conoscenze precedenti.

<a name="chapter-04"></a>

## 4. Un mercato anticipa davvero l'altro?

![Illustrazione 4: Un mercato anticipa davvero l'altro?](figure-04-lead-lag.svg)

*① Causa comune. ② A anticipa B: un’altra ipotesi da verificare.*

Muoversi nello stesso senso non dimostra che A guidi B. Due prezzi possono salire insieme perché sono cambiate le aspettative o la propensione al rischio o perché entrambi hanno ricevuto la stessa notizia. Potrebbero muoversi insieme solo in un periodo specifico. La relazione può invertirsi quando cambia la liquidità o un'altra informazione acquista peso.

Qui **anticipare** esprime una domanda pratica: dopo aver osservato A, possiamo individuare un movimento di B non ancora avvenuto e accessibile a un prezzo realistico? L'orario precedente di un dato di A non basta. Se un mercato è aperto nel fine settimana e l'altro apre lunedì, l'anticipo potrebbe dipendere solo dal calendario.

Direzione e proporzione sono cose diverse. «A è salito dell'1% e B del 2%» non stabilisce un rapporto di due a uno. Bisognerebbe verificare se si ripete con movimenti piccoli o grandi, con ribassi, in sedute tranquille e con notizie diverse. Una relazione presente in un solo tipo di situazione può comunque essere interessante. Non possiamo però chiamarla universale.

Un riferimento utile è quello che si può dedurre dal solo B. Se entrambe le versioni hanno risultati simili, l'informazione aggiuntiva può sembrare impressionante senza avere valore pratico. Se la differenza scompare dopo aver considerato ritardi e costi, questo è già un risultato sulla sua utilità operativa.

**Prova tu:** hai sei eventi in cui A si è mosso per primo. In quattro entrambi i mercati hanno ricevuto la stessa notizia mentre B era chiuso. Negli altri due B era aperto. Quali sono il miglior punto di partenza per studiare un anticipo? I due casi con B aperto, ma sono troppo pochi per affermazioni forti. Gli altri quattro insegnano comunque qualcosa sugli orari di negoziazione. Non vanno scartati: vanno etichettati correttamente.

Il metodo può passare dalle criptovalute al mercato valutario e all'energia: controllare gli orari, confrontare con un'alternativa semplice, calcolare i costi e cercare un caso che contraddica l'idea. Non presumiamo che le singole regole si trasferiscano con il metodo. Un vantaggio in un contesto non giustifica di applicare la stessa decisione ovunque.

<a name="chapter-05"></a>

## 5. Che cosa rimane dopo i costi

![Illustrazione 5: Che cosa rimane dopo i costi](figure-05-after-costs.svg)

*Movimento sul grafico → differenza tra prezzi eseguibili → risultato al netto delle commissioni. Dati inventati.*

Sul grafico salta all'occhio il movimento del prezzo. Il risultato dipende anche dalla differenza tra denaro e lettera, dalle commissioni e dalla dimensione dell'ordine. Lo **spread denaro-lettera** è la distanza tra la migliore proposta d'acquisto e la migliore proposta di vendita. Lo **slittamento** è la differenza tra il prezzo di esecuzione atteso e quello disponibile o ottenuto. La **liquidità** non indica solo se qualcuno sta negoziando, ma anche quanto si può comprare o vendere senza spostare significativamente il prezzo.

**Esempio fittizio in PLN:** il grafico suggerisce un acquisto a 100 e una vendita a 102. Le proposte eseguibili implicano invece un acquisto a 100,60 e una vendita a 101,40. Due zloty diventano ottanta centesimi. Se le commissioni complessive sono novanta centesimi, il risultato è **−0,10 PLN**, anche se il grafico è salito. La differenza fra i prezzi sul grafico e le quotazioni disponibili è già compresa nei prezzi di esecuzione modellati. Non la sottraiamo una seconda volta.

| Che cosa misuriamo | Valore fittizio | Che cosa indica |
|---|---:|---|
| Differenza tra i prezzi sul grafico | +2,00 PLN | Movimento di riferimento, non il risultato operativo |
| Differenza tra vendita e acquisto eseguibili | +0,80 PLN | Risultato prima delle commissioni |
| Commissioni totali | −0,90 PLN | Costo dei due lati dell'operazione |
| Risultato dopo le commissioni | **−0,10 PLN** | Che cosa rimane nel modello dopo il regolamento |

Un esempio semplice tralascia alcuni costi. Il finanziamento di uno strumento può dipendere dalla durata della posizione. Quando cambia il mese del contratto, bisogna distinguere il movimento del mercato dall'effetto del passaggio tra contratti. Se calcoliamo in PLN ma negoziamo in un'altra valuta, il rendimento della posizione può differire dalla variazione del valore in PLN. Quando una componente è pertinente al test, va mostrata a parte.

È importante confrontare la stessa scala. L'utile di una singola operazione non cancella una perdita dell'intero portafoglio. Una commissione fissa può incidere poco su un grosso acquisto e molto su uno piccolo. D'altra parte, un ordine grande può avere un'esecuzione peggiore. «Una posizione più grande rende la stessa percentuale» e «più operazioni significano più guadagno in proporzione» sono ipotesi, non risultati.

Un modello può sottrarre le commissioni al centesimo. L'incertezza maggiore può riguardare invece la possibilità di eseguire la quantità prevista al prezzo ipotizzato. Se conosciamo solo l'ultimo prezzo, dobbiamo mostrare come cambia il risultato con un'esecuzione peggiore o dire che i dati non bastano. Più decimali non rendono più affidabile un ingresso ipotetico.

**Prova tu:** una strategia vince otto volte 1 PLN e perde due volte 5 PLN. L'80% di successi garantisce un guadagno? No: 8 PLN meno 10 PLN fa **−2 PLN** prima delle commissioni. Oltre alla percentuale di successo, un rapporto deve indicare la dimensione delle vincite, delle perdite e dei cali lungo il percorso.

<a name="chapter-06"></a>

## 6. Quando ha senso restare fuori

![Illustrazione 6: Quando ha senso restare fuori](figure-06-no-trade.svg)

*Illustrazione 6. Quando ha senso restare fuori.*

Non avere posizioni è un esito, ma non ha sempre lo stesso significato. Se il sistema disponeva di dati validi che non giustificavano l'ingresso, ha scelto di restare fuori. Se mancava una quotazione corrente, non aveva dati sufficienti. Se lo strumento non era supportato o una verifica tecnica non è passata, è stato bloccato. Sul portafoglio le tre situazioni possono sembrare identiche. Per ciò che impariamo, sono diverse.

| Che cosa è successo | Come leggere l'assenza di operazioni |
|---|---|
| C'erano informazioni, ma non giustificavano un ingresso | Decisione consapevole di restare fuori |
| Mancavano una quotazione corrente o dati importanti | Opportunità non valutata; dati insufficienti |
| Strumento non supportato oppure verifica fallita | Blocco tecnico, non segnale di mercato |
| Il tentativo di ingresso non è stato eseguito a un prezzo disponibile | Nessuna esecuzione; non contiamo operazioni fittizie |

Quando valutiamo una regola per saltare gli ingressi, non guardiamo solo alle perdite evitate. Contiamo anche le vincite mancate. Se una regola elimina una perdita di 8 PLN ma salta tre vincite da 4 PLN, in questo caso semplificato peggiora il risultato di 4 PLN. Non significa che sia inutile: potrebbe ridurre il rischio in circostanze difficili. Ma dobbiamo descrivere quell'effetto come riduzione del rischio, non come miglioramento del rendimento.

Sono utili tre confronti distinti: restare in liquidità, usare la stessa impostazione senza il filtro aggiuntivo, usare un riferimento semplice sullo stesso mercato. La liquidità indica se agire ha aggiunto qualcosa. Il caso senza filtro aiuta a capire se il filtro ha migliorato il processo. Il riferimento semplice indica se la complessità aggiunge qualcosa a un'alternativa elementare. Tutti richiedono le stesse finestre, un rischio confrontabile e costi trattati con coerenza.

Una volta aperta la posizione, la domanda cambia. All'ingresso chiediamo se c'è un'opportunità giustificata. Più tardi, chiediamo se il motivo originale regge ancora. È una direzione di ricerca, non la dichiarazione di una funzione già implementata. In particolare, «si riprenderà» non deve discendere da quanto la posizione ha già perso. Per studiare la gestione di una posizione aperta servono informazioni nuove disponibili in quel momento e una distinzione tra decisione del sistema e fine programmata del test.

<a name="chapter-07"></a>

## 7. Come distinguiamo un risultato interessante da una prova

![Illustrazione 7: Come distinguiamo un risultato interessante da una prova](figure-07-evidence.svg)

*Illustrazione 7. Come distinguiamo un risultato interessante da una prova.*

Prima formuliamo una domanda che possa ricevere una risposta negativa. «A volte il mercato A aiuta» non ha confini. «In eventi confrontabili, aggiungere informazioni da A migliora i risultati al netto dei costi rispetto allo stesso approccio senza A» è invece una tesi che può fallire. Bisogna comunque stabilire in anticipo quali eventi sono confrontabili e che cosa significa miglioramento. Nel quaderno pubblico spieghiamo il principio, senza svelare i criteri privati.

Poi separiamo il periodo in cui abbiamo sviluppato l'idea da quello in cui la valutiamo. Una volta visto il risultato e corretta la regola, quella porzione di dati non è più nuova. Può ancora servire per imparare, ma non è più una prova indipendente. Il problema peggiora se proviamo molte varianti e parliamo solo di quella vincente. [Bailey e coautori](https://escholarship.org/uc/item/4w1110bb) discutono il sovradattamento dei test storici.

Anche l'indipendenza conta. Cinque movimenti consecutivi intorno alla stessa notizia non sono necessariamente cinque prove indipendenti. Dieci attività che reagiscono a un titolo possono dire molto su un evento e poco sulla possibilità di rivedere la relazione il mese prossimo. Un rapporto più lungo non risolve il problema. Servono altri eventi, altri periodi e limiti espliciti a ciò che si può dedurre.

Verifichiamo come reagiscono i risultati al variare delle ipotesi. La conclusione resiste a un'esecuzione peggiore? Dipende da un giorno eccezionale? Proviene da un mercato rimasto rialzista per tutto il test? Pochi casi negativi annullano molti piccoli guadagni? L'analisi di sensibilità deve cercare dove l'idea smette di funzionare. Non è una gara alla tabella più bella.

Un risultato negativo o incerto può essere raccontato onestamente in modi distinti. «Questa versione ha perso al netto dei costi in questo campione» è più specifico di «non abbiamo dati sufficienti». Entrambe le frasi sono diverse da «il test non è partito per un problema tecnico». Nessuna prova per forza che l'idea sia impossibile o che funzionerà sicuramente dopo qualche ritocco. Annotiamo ciò che la prova chiarisce e ciò che lascia aperto.

### Che cosa ci convince di meno e di più

Non ci convince granché una singola operazione positiva, la schermata di una buona settimana, un'alta percentuale di successi senza la dimensione di utili e perdite o un ottimo risultato sugli stessi dati usati per creare la regola. Sarebbe più convincente una prova con confronti stabiliti prima, casi negativi inclusi e risultati che tengono su dati nuovi, dopo costi realistici. Anche allora, le condizioni possono cambiare.

<a name="chapter-08"></a>

## 8. Tre casi di studio pubblici

![Illustrazione 8: Tre casi di studio pubblici](figure-08-cases.svg)

*Illustrazione 8. Tre casi di studio pubblici. Esempio inventato.*

I numeri qui sotto sono tutti fittizi. Non provengono dal diario privato di NUMFECT, non sono impostazioni di una strategia e non indicano quando piazzare ordini.

### A. Criptovalute nel fine settimana, petrolio il lunedì

Sabato esce una notizia importante. Le criptovalute sono aperte e scendono. Lunedì il petrolio apre più alto della chiusura del venerdì. Su un grafico unico è facile dire che le criptovalute «hanno anticipato» il petrolio. Ma entrambi i movimenti potrebbero derivare dalla stessa notizia. Abbiamo visto prima reagire le criptovalute perché erano negoziate, mentre quei prezzi del petrolio non erano disponibili nel fine settimana.

**Domanda da verificare:** dopo l'apertura del lunedì, il movimento delle criptovalute aggiunge qualcosa oltre alle informazioni pubbliche e al salto di apertura? Se gran parte del movimento del petrolio avviene fra venerdì e lunedì, non attribuirlo a una posizione aperta lunedì. Confronta solo ciò che rimane dopo il primo prezzo eseguibile.

**Che cosa può smentirla:** considerando informazioni condivise e costi, l'osservazione delle criptovalute non migliora il risultato. Il grafico può restare vistoso senza dimostrare un vantaggio. Dati giornalieri come la [serie Brent spot di EIA](https://www.eia.gov/dnav/pet/hist/rbrteD.htm) danno contesto, ma non stabiliscono il prezzo di esecuzione di uno strumento.

### B. Elettricità più economica al sabato nonostante il vento debole

Immagina un prezzo medio dell'elettricità di 400 PLN/MWh per venerdì e 240 PLN/MWh per sabato. Qualcuno presume sia tornato il vento. Nell'esempio la previsione del vento resta debole, ma nel fine settimana cala la domanda prevista. Un'altra persona nota prezzi più bassi in una zona vicina e li indica come unica causa. Può avere ragione, ma le due medie non bastano.

**Domanda da verificare:** con previsioni simili di vento e sole, un cambiamento della domanda attesa aiuta a spiegare il cambiamento di prezzo? Distingui le previsioni disponibili prima dell'asta, le informazioni sui mercati circostanti e i dati effettivi della consegna. Tieni separati i prezzi delle diverse zone: il collegamento non equivale a prodotti identici né a una causa uguale per tutti.

**Che cosa può smentirla:** considerando gli altri cambiamenti, l'effetto del fine settimana svanisce, oppure a previsioni simili seguono esiti diversi nelle sedute successive. Un sabato convincente non fissa una regola. Lo studio resta interessante anche se ci limitiamo a osservare l'elettricità e non facciamo mai un'operazione simulata sul mercato elettrico.

### C. Un filtro che evita perdite ed elimina vincite

Immagina venti opportunità fittizie. Senza regola aggiuntiva, il risultato è +12 PLN al netto dei costi. Con il filtro si saltano otto posizioni, tra cui alcune perdenti. Le perdite evitate valgono 9 PLN, ma le vincite mancate 14 PLN. La versione filtrata finisce a +7 PLN. In una presentazione si potrebbe dire la verità affermando che il filtro «ha evitato diverse perdite» e fuorviare lo stesso, omettendo l'altra metà.

**Domanda da verificare:** il filtro migliora ciò che volevamo migliorare? Se l'obiettivo era il guadagno, qui no. Se cercavamo una perdita massima dal picco minore, il bilancio finale non risponde. Serve vedere come è variato il portafoglio nel tempo e confrontare il rischio.

**Che cosa può smentirla:** il filtro non fa meglio del saltare lo stesso numero di posizioni in condizioni simili o l'effetto svanisce in un altro periodo. Non abbiamo allora una prova che la regola specifica aggiunga qualcosa oltre a negoziare di meno.

### Una domanda per tutti e tre i casi

Per ogni caso scrivi due frasi: «Che cosa sapevo prima di decidere?» e «Che cosa ho saputo solo dopo?». Se la seconda frase cambia ciò che il sistema avrebbe dovuto sapere in anticipo, il test va corretto. Poi chiediti che cosa sarebbe successo senza agire o con una decisione più semplice. Queste tre domande descrivono il lavoro meglio della sola percentuale finale.

<a name="chapter-09"></a>

## 9. Che cosa troverai nei nostri rapporti

![Illustrazione 9: Che cosa troverai nei nostri rapporti](figure-09-report.svg)

*Illustrazione 9. Che cosa troverai nei nostri rapporti.*

Una nota pubblica deve essere comprensibile senza leggere il codice. Deve rispondere a cinque domande:

1. **Che cosa abbiamo verificato?** Un quesito preciso, non una promessa generica di vantaggio.
2. **Con quali dati?** Dati simulati o storici, osservazioni pubbliche e, se serve, periodo e categorie di costo.
3. **Con che cosa l'abbiamo confrontato?** Liquidità, una versione più semplice o un altro riferimento pertinente.
4. **Che cosa è successo e dove ha fallito?** Vale anche per un risultato negativo o inconcludente.
5. **Che cosa non dimostra il test?** Esecuzione tecnica, risultato di ricerca e redditività sul mercato reale sono tre affermazioni distinte.

Una nota potrebbe dire: «Abbiamo verificato se una fonte in più migliorasse una decisione ricostruita. Dopo aver tenuto conto del ritardo con cui l'informazione diventava utilizzabile, l'effetto non ha retto dopo i costi. Il risultato vale per il campione e non chiarisce che cosa accada in altri periodi». Fa meno scena di «abbiamo trovato un vantaggio», ma chi legge sa a che punto siamo.

Non creeremo una cifra da copertina da un risultato che nessuno ha misurato. Un test di un minuto che guadagna su prezzi sintetici resta un test. Moltiplicarlo per i minuti di un giorno risponde a una domanda aritmetica, non dice che cosa è accaduto in un giorno. Le opportunità negoziabili, i costi e le perdite richiedono misure a parte. Non trasformiamo numeri ipotetici in promesse promozionali.

Il confine della pubblicazione è semplice: condividiamo domande, modo di valutare le prove e conclusioni da diffondere, descritte con cura. Non condividiamo codice sorgente, file privati, soglie e impostazioni delle decisioni, configurazioni dei portafogli, registri operativi, credenziali o collegamenti all'infrastruttura privata. Si può capire che cosa verifichiamo senza istruzioni per ricostruire il motore.

Oggi il vantaggio principale per chi lo utilizzerà è poter esaminare una decisione senza aprire un conto reale. Per il progetto il vantaggio è altrettanto concreto: possiamo scartare prima le idee deboli e impiegare più tempo in esperimenti che chiariscono qualcosa. Questo è progresso anche quando la conclusione più importante della settimana è «ancora non lo sappiamo».

<a name="chapter-10"></a>

## 10. Glossario e fonti

![Illustrazione 10: Glossario e fonti](figure-10-glossary.svg)

*Illustrazione 10. Glossario e fonti.*

| Termine | Significato pratico |
|---|---|
| Paper trading | Simulazione con capitale virtuale, senza ordini o denaro reali |
| Quotazione | Proposta d'acquisto o di vendita disponibile, non necessariamente l'ultimo prezzo |
| Spread | Differenza tra denaro e lettera |
| Slittamento | Differenza tra prezzo di esecuzione atteso e prezzo ottenuto |
| Riferimento (benchmark) | Alternativa per giudicare un risultato, come restare in liquidità |
| Drawdown | Quanto è sceso il valore del portafoglio dal precedente picco |
| Anticipo | Se l'osservazione di un mercato aiuta a valutare un movimento successivo di un altro |
| Test indipendente | Valutazione su dati non usati per scegliere la regola |
| Prezzo di riferimento | Valore usato per osservazione o valutazione, non sempre eseguibile |

**Per approfondire:** [ENTSO-E: mercato europeo del giorno prima](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/), [EIA: rilevazioni giornaliere Brent spot](https://www.eia.gov/dnav/pet/hist/rbrteD.htm), [Banca Nazionale di Polonia: calendario dei tassi di cambio](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/) e [Bailey e coautori: sovradattamento nei test storici](https://escholarship.org/uc/item/4w1110bb). Sono riferimenti didattici, non un elenco di fornitori privati di dati o integrazioni attive.

Un buon sistema deve saper rispondere «perché?» e «che cosa non so?». Stiamo costruendo NUMFECT perché entrambe le risposte compaiano accanto al risultato.

[NUMFECT su X](https://x.com/NUMFECT)

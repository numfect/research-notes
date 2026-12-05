# NUMFECT | Qu’est-ce que le marché a déjà intégré dans ses prix ?

[English](README.md) · [Polski](README.pl.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · **Français** · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**Ne pas prendre de position, c’est aussi une position.**

NUMFECT est un prototype qui permet de tester des décisions sans risquer d’argent réel. Ce guide public explique ce que nous suivons sur les marchés des cryptomonnaies, des changes et sur des marchés moins suivis, ce que nous considérons comme une preuve et pourquoi nous comparons la prise de position à l’abstention. Tous les exemples chiffrés sont fictifs. Ce guide ne contient ni code source, ni règles d’exécution, ni résultats de tests privés.

**Temps de lecture : environ 30 minutes, exemples et exercices courts compris.**

### Sommaire

1. [Ce que nous construisons et où nous en sommes](#chapter-01)
2. [Ce que nous suivons](#chapter-02)
3. [Ce que l’on savait au moment de décider](#chapter-03)
4. [Un marché en devance-t-il un autre ?](#chapter-04)
5. [Ce qui reste après les coûts](#chapter-05)
6. [Quand rester à l’écart a du sens](#chapter-06)
7. [Comment distinguer un résultat intéressant d’une preuve](#chapter-07)
8. [Trois études de cas publiques](#chapter-08)
9. [Ce que vous verrez dans les rapports](#chapter-09)
10. [Glossaire et sources](#chapter-10)

<a name="chapter-01"></a>

## 1. Ce que nous construisons et où nous en sommes

![Illustration 1: Ce que nous construisons et où nous en sommes](figure-01-prototype.svg)

*Illustration 1. Ce que nous construisons et où nous en sommes.*

Imaginez que vous consultiez un graphique le soir. Vous voyez où le prix a chuté, où il a rebondi et où « il suffisait d’acheter ». C’est une description exacte du graphique, mais pas de la décision à prendre. Le matin, vous ne saviez pas ce qui allait arriver. Lorsque vous avez remarqué le changement, le marché avait peut-être déjà intégré l’essentiel de l’information. Le prix à l’écran pouvait sembler meilleur que le prix réellement accessible à l’achat. Et si vous étiez entré, vous n’auriez pas su avec certitude s’il fallait attendre ou sortir.

NUMFECT doit nous ramener à ce moment. Nous voulons savoir quelles informations étaient disponibles, quelle décision elles justifiaient, ce qui aurait pu empêcher l’exécution et quel résultat aurait subsisté après les coûts. Un utilisateur doit pouvoir distinguer : « le système a repéré une occasion possible », « le simulateur a ouvert une position » et « la position a rapporté de l’argent ». Ces affirmations se confondent facilement.

Nous commençons par les cryptomonnaies en **mode simulation**, c’est-à-dire avec de l’argent virtuel. Le prototype a mené à bien un cycle contrôlé d’achat, de vente et de comptabilisation des frais. Lors d’un autre essai, il n’a pas ouvert de positions sur des marchés non pris en charge par cette version. Ce sont deux réussites techniques distinctes : correctement comptabiliser une opération et correctement refuser d’en effectuer une. Aucune ne démontre la rentabilité d’une stratégie. Ce guide ne propose pas de négociation en direct, ne publie pas de signaux et ne promet aucun rendement.

Le produit que nous visons devrait servir même si une stratégie échoue. Si la réponse est « le graphique était prometteur, mais la règle perd après les coûts », le test a rempli sa mission : il nous a permis d’abandonner l’idée sans perdre d’argent réel. C’est aussi pourquoi nous ne voulons pas mesurer les progrès uniquement au nombre de nouveaux indicateurs, d’automatisations ou d’opérations.

Nous distinguons trois choses : une **observation** dit ce qui s’est passé, un **test** vérifie une explication, et une **conclusion** dit ce que le test a véritablement permis de trancher. Un bon récit ne remplace pas le test, et un test techniquement réussi ne prouve pas l’existence d’un avantage en négociation. Ce carnet porte sur les questions et le niveau de preuve. La logique d’exécution, les paramètres et les éléments de recherche exclusifs restent privés.

<a name="chapter-02"></a>

## 2. Ce que nous suivons

![Illustration 2: Ce que nous suivons](figure-02-markets.svg)

*Illustration 2. Ce que nous suivons.*

| Domaine | Ce que nous voulons comprendre | Notre approche actuelle |
|---|---|---|
| Cryptomonnaies | La dynamique des mouvements, les différences de liquidité et la part du mouvement qui subsiste après la première réaction | Priorité actuelle du prototype de simulation |
| Marché des changes (FX) | L’effet des horaires de négociation, des informations communes et de la devise d’évaluation sur les comparaisons | Axe de recherche futur |
| Énergie | L’effet de la météo, de la demande et des contraintes d’offre sur les prix de l’électricité, du gaz naturel et du pétrole | Observation et questions à tester |
| Émissions, métaux, fret et eau | Ce que mesurent les différentes séries et quand elles permettent de comprendre un autre marché | Observation ; une valeur publiée n’est pas nécessairement un prix auquel on peut négocier |

### Cryptomonnaies : des graphiques semblables ne font pas des marchés identiques

Quand une grande cryptomonnaie bouge, de nombreux autres actifs peuvent réagir au même moment. Nous ne voulons pas compter les courbes qui se ressemblent ; nous cherchons à distinguer un mouvement commun d’un véritable décalage entre marchés. Un actif moins important peut afficher une variation en pourcentage plus forte tout en offrant moins de liquidité. Si une seule petite transaction a actualisé le dernier cours, le graphique peut suggérer une occasion qu’un ordre plus gros ne pourrait pas saisir.

Il faut aussi regarder **dans quelle devise le résultat est mesuré**. Un actif peut s’apprécier en zlotys polonais tout en baissant par rapport à l’actif qui a servi à l’acheter. Si l’on se demande « combien vaut maintenant ma position en PLN ? », l’évaluation en zlotys est la bonne mesure. Si l’on se demande « cet échange m’a-t-il laissé davantage d’unités de la devise de départ ? », c’est la paire négociée qui compte. Les réponses peuvent différer et toutes deux être justes.

### Changes : un mouvement de devise ou un changement de conditions ?

Deux paires peuvent réagir de façon semblable parce qu’elles ont une devise en commun ou parce que les deux marchés ont reçu la même information macroéconomique. Nous voulons distinguer cette situation d’un cas où l’observation sur le premier marché aide à anticiper un mouvement ultérieur du second. Il faut comparer des périodes concordantes, définir un point de départ clair et vérifier ce qui était déjà connu.

Un taux de référence est utile pour valoriser un portefeuille, mais ne correspond pas à une offre d’achat ou de vente disponible au moment de la décision. Impossible d’évaluer une entrée le matin à un taux publié plus tard en prétendant que le système le connaissait. Nos rapports doivent distinguer un taux utilisé en comptabilité des données de marché servant à rejouer la décision. La Banque nationale de Pologne explique son [calendrier de publication des taux de change](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/).

### Énergie : le monde physique est dans le prix

Le prix de l’électricité pour un jour de livraison donné peut dépendre de la demande attendue, de la production disponible, de la météo et des capacités de transport. Ce n’est pas simplement un chandelier de plus à juxtaposer à un graphique de cryptomonnaie. Pour les données du marché journalier, nous séparons le jour de livraison du moment où le résultat de l’enchère a été publié. « Que pouvait savoir le système avant l’enchère ? » n’est pas « quel temps a-t-il fait ? ». [ENTSO-E](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/) présente le couplage des marchés européens à un jour.

Pour le pétrole et le gaz, nous distinguons un choc d’actualité d’une contrainte d’offre confirmée. Une hypothèse est qu’un mouvement a plus de chances de se poursuivre si le problème physique persiste. Cela ne garantit pas l’utilité de l’information : au moment où la contrainte est confirmée publiquement, les anticipations sur son ampleur peuvent déjà être dans le prix. Les deux choses sont possibles. La comparaison d’événements similaires nous aide à établir s’il reste régulièrement un mouvement après la confirmation.

### Marchés moins suivis : un indice informe, mais ne passe pas d’ordre

Un indice de fret renseigne sur les coûts de transport d’un segment donné. Ce n’est pas un tarif unique pour toutes les marchandises et toutes les routes. Un indice de l’eau décrit une partie définie du marché, pas un prix universel de l’eau. Un contrat sur une matière première, un indice et un produit coté qui donne une exposition à cette matière première peuvent afficher des prix différents et se comporter autrement. Un écart n’est pas forcément une erreur. Identifions d’abord ce que mesure chaque série.

Si une série suit les séances de négociation et qu’une autre est mise à jour chaque semaine, reconduire la dernière observation ne crée pas de données nouvelles. Lorsque le mois du contrat change, précisons si nous comparons le même contrat ou une série raccordée suivant une règle explicite. Ces séries nous aident à poser de meilleures questions. Elles ne prouvent aucun bénéfice sur une position qui n’a jamais été rejouée.

### Comment lire cette carte

C’est une carte de nos intérêts de recherche, pas une liste de fonctions déjà achevées. Notre intérêt pour un marché ne signifie ni que nous disposons de données de qualité suffisante, ni que nous pouvons passer des ordres, ni que nous avons trouvé un avantage. Nous vérifions ces éléments séparément. Un marché nous intéresse parfois précisément parce qu’il éclaire un mouvement ailleurs, même si nous n’y simulons jamais d’opération.

<a name="chapter-03"></a>

## 3. Ce que l’on savait au moment de décider

![Illustration 3: Ce que l’on savait au moment de décider](figure-03-clock.svg)

*09 h 10 marque l’entrée fictive. La hausse jusqu’à 108 a eu lieu avant.*

Un graphique peut masquer plusieurs horloges. La première indique la date de l’événement. La deuxième, le moment où l’information est devenue publique. La troisième, le moment où une cotation réellement utilisable est devenue disponible. Si une source est retardée ou révise ses chiffres après publication, il faut aussi distinguer la version disponible sur le moment de celle visible après coup.

**Exemple fictif :** le marché A commence à monter à 09:00. L’information est rendue publique à 09:04. La première cotation utilisable du marché B paraît à 09:10. B est déjà passé de 100 à 108 ; à 09:30 il vaut 109. Si nous testons une décision prise après la nouvelle, le trajet de 100 à 108 ne fait pas partie de notre résultat. À partir du point d’entrée disponible, le prix ne gagne que 1, soit environ 0,93 % avant coûts. Si le prix réellement proposé à la vente est encore plus élevé, il reste moins du mouvement.

Le mouvement de A n’est pas pour autant dénué d’intérêt. Il pourrait être utile à quelqu’un disposant d’une autre règle, d’une source plus rapide ou d’un autre instrument. Cela signifie seulement que nous ne pouvons pas emprunter un meilleur point d’entrée passé et attribuer son résultat à une décision plus tardive.

Le chandelier a son propre piège. Connaître les extrêmes d’une barre ne dit pas nécessairement lequel est arrivé en premier. Si le passage par ces deux niveaux pouvait conduire à des résultats opposés, il est injustifié de sélectionner celui qui nous arrange. De meilleures données peuvent lever le doute. Sinon, mieux vaut indiquer une fourchette de résultats ou déclarer le cas non résolu.

**Essayez :** la dernière transaction sur B s’est faite à 108, mais la première offre à laquelle vous pouviez acheter était à 108,50. À 09:30, vous pouviez sortir à 108,70, pas à 109. Que reste-t-il ? Seulement 0,20 par unité avant frais, et non 1,00. Si les frais aller-retour sont de 0,25 par unité, la position perd de l’argent. C’est la différence entre observer un graphique et modéliser un résultat exécutable.

La météo donne un autre exemple. Pour évaluer une décision avant une enchère d’électricité, comparons la prévision connue alors au prix ultérieur. Ne lui substituons pas la production mesurée ni une meilleure prévision publiée le lendemain. Les données sur ce qui s’est produit peuvent expliquer le résultat. On ne peut pas les déplacer dans le passé et les présenter comme un savoir préalable.

<a name="chapter-04"></a>

## 4. Un marché en devance-t-il un autre ?

![Illustration 4: Un marché en devance-t-il un autre ?](figure-04-lead-lag.svg)

*① Cause commune. ② A devance B : une autre hypothèse, à vérifier.*

Une direction similaire ne montre pas que A entraîne B. Deux prix peuvent monter ensemble parce que les anticipations ont changé, parce que l’appétit pour le risque a évolué ou parce que la même information a atteint les deux marchés. Leurs mouvements peuvent aussi coïncider pendant une période précise seulement. La relation peut s’inverser avec la liquidité ou si une autre information devient plus importante.

Dans ce guide, **devancer** correspond à une question pratique : une fois A observé, peut-on identifier un mouvement sur B qui ne s’est pas encore produit et auquel on pourrait encore accéder à un prix réaliste ? Il ne suffit pas que A affiche un horaire plus précoce. Si un marché négocie le week-end et que l’autre ouvre le lundi, le décalage peut simplement refléter leurs calendriers.

Direction et proportionnalité sont deux choses distinctes. « A monte de 1 % et B monte de 2 % » n’établit pas une relation de deux pour un. Il faudrait vérifier si elle se reproduit pour des mouvements plus petits ou plus grands, sur des baisses, pendant des séances calmes et après différentes annonces. Si elle n’apparaît que dans un type de situation, ce peut être intéressant. Ce n’est pas pour autant une règle universelle.

Une référence utile est ce que l’on peut déduire à partir de B seul. Si les deux versions fonctionnent de façon semblable, l’information supplémentaire peut sembler impressionnante sans rien ajouter en pratique. Si l’écart disparaît en tenant compte des délais et des coûts, cela répond à la question de son utilité en négociation.

**Essayez :** vous avez six événements où A a réagi en premier. Dans quatre cas, la même nouvelle est parvenue aux deux marchés quand B était fermé. Dans les deux autres, B était déjà ouvert. Quels cas sont un meilleur point de départ pour rechercher un décalage ? Les deux avec B ouvert, mais c’est trop peu pour une conclusion forte. Les quatre autres peuvent nous renseigner sur les horaires de négociation. Ils ne sont pas à exclure, mais à qualifier correctement.

Une même méthode peut passer des cryptomonnaies aux changes et à l’énergie : vérifier l’horloge, comparer à une alternative simple, compter les coûts et chercher un exemple qui contredit l’idée. Nous ne présumons pas que les règles particulières se transfèrent avec la méthode. Un avantage dans un domaine n’autorise pas à appliquer partout les mêmes décisions.

<a name="chapter-05"></a>

## 5. Ce qui reste après les coûts

![Illustration 5: Ce qui reste après les coûts](figure-05-after-costs.svg)

*Mouvement sur le graphique → écart entre les prix exécutables → résultat après frais. Données fictives.*

Sur un graphique, la variation de prix saute aux yeux. Le résultat dépend aussi de l’écart entre l’achat et la vente, des frais et de la taille de l’ordre. Le **spread**, ou écart acheteur-vendeur, sépare la meilleure offre d’achat et la meilleure offre de vente. Le **glissement** est l’écart entre le prix d’exécution attendu et celui qui est accessible ou obtenu dans les conditions considérées. La **liquidité** ne dit pas seulement si quelqu’un traite : elle indique aussi ce que l’on peut acheter ou vendre sans déplacer sensiblement le prix.

**Exemple fictif en PLN :** le graphique suggère d’acheter à 100 et de vendre à 102. Les offres exécutables impliquent d’acheter à 100,60 et de vendre à 101,40. Deux zlotys deviennent quatre-vingts groszy, les centimes du zloty. Si les frais réunis sont de quatre-vingt-dix groszy, le résultat est de **−0,10 PLN**, alors même que le graphique monte. L’écart entre les repères du graphique et les offres disponibles figure déjà dans les prix d’exécution modélisés. On ne le déduit pas une seconde fois.

| Ce que nous mesurons | Valeur fictive | Ce que dit le chiffre |
|---|---:|---|
| Écart entre les prix du graphique | +2,00 PLN | Variation de référence, non résultat d’une opération |
| Écart entre la vente et l’achat exécutables | +0,80 PLN | Résultat avant les commissions |
| Frais totaux | −0,90 PLN | Coût cumulé de l’achat et de la vente |
| Résultat après frais | **−0,10 PLN** | Ce que laisse le modèle après le règlement |

Certains coûts n’apparaissent pas dans un exemple simple. Le coût d’un instrument qui demande un financement peut dépendre du temps de détention. Quand on change de mois de contrat, il faut distinguer le mouvement du marché de l’effet du passage d’un contrat à l’autre. Si l’on calcule en PLN mais négocie dans une autre devise, le rendement propre de la position peut différer de l’évolution de sa valeur en PLN. Chaque composante applicable doit apparaître à part.

Il faut comparer les mêmes échelles. Le bénéfice d’une transaction ne compense pas à lui seul une perte sur tout le portefeuille. Un forfait peut être faible pour un gros achat et important pour un petit. Inversement, un gros ordre peut subir une moins bonne exécution. « Une position plus grosse rapporte le même pourcentage » et « plus de transactions rapportent proportionnellement plus » sont des hypothèses, pas des résultats.

Un modèle peut déduire les frais au centime près. La plus grosse inconnue peut toutefois être la possibilité d’exécuter la taille retenue au prix d’entrée proposé. Si l’on ne connaît que le dernier prix traité, il vaut mieux montrer comment le résultat change avec une exécution dégradée ou dire que les données ne permettent pas de trancher. Ajouter des décimales ne rend pas plus fiable une entrée supposée.

**Essayez :** une stratégie gagne huit fois 1 PLN et perd deux fois 5 PLN. Un taux de réussite de 80 % implique-t-il un bénéfice ? Non : 8 PLN de gains moins 10 PLN de pertes donnent **−2 PLN** avant frais. Outre le taux de réussite, un rapport doit indiquer la taille des gains et des pertes et l’ampleur des reculs en cours de route.

<a name="chapter-06"></a>

## 6. Quand rester à l’écart a du sens

![Illustration 6: Quand rester à l’écart a du sens](figure-06-no-trade.svg)

*Illustration 6. Quand rester à l’écart a du sens.*

Ne pas avoir de position est un résultat, mais il n’a pas toujours la même signification. Si le système avait des données valides qui ne justifiaient pas d’entrer, il a décidé de s’abstenir. S’il n’avait pas de cotation à jour, les données manquaient. Si le marché n’était pas pris en charge ou si un contrôle technique a échoué, il a été bloqué. Pendant un instant, ces trois situations se ressemblent pour le portefeuille. Pour ce que nous apprenons, elles diffèrent.

| Ce qui s’est passé | Signification de « pas d’opération » |
|---|---|
| On avait des informations, mais elles ne justifiaient pas d’entrer | Choix délibéré de rester à l’écart |
| Une cotation actuelle ou une donnée importante manquait | L’occasion n’a pas été évaluée ; données insuffisantes |
| Le système ne prenait pas l’instrument en charge ou un contrôle a échoué | Blocage technique, pas un signal de marché |
| Une entrée tentée n’a pas été exécutée à un prix disponible | Pas d’exécution ; pas de transaction fictive comptabilisée |

Pour évaluer une règle qui écarte certaines entrées, nous ne regardons pas seulement les pertes évitées. Nous comptons aussi les gains manqués. Si la règle supprime une perte de 8 PLN mais aussi trois gains de 4 PLN, le résultat recule de 4 PLN dans cet exemple simplifié. Cela ne veut pas forcément dire que la règle ne vaut rien. Elle a pu réduire le risque dans des conditions difficiles. Présentons cet effet pour ce qu’il est, sans l’appeler une hausse du rendement.

Trois comparaisons sont utiles : rester en liquidités, reprendre la même approche sans le filtre ajouté, et employer une référence simple sur ce marché. Les liquidités disent si agir a apporté quelque chose. La version sans filtre permet de juger l’effet du filtre. Une référence simple montre si la complexité apporte quelque chose au-delà d’une solution évidente. Toutes les comparaisons doivent porter sur les mêmes périodes, un risque comparable et des coûts traités de façon cohérente.

Une fois la position ouverte, la question change. À l’entrée, nous demandons si l’occasion est justifiée. Ensuite, si sa raison initiale tient encore. C’est un axe de recherche, pas une déclaration de mise en œuvre. En particulier, « ça va remonter » ne devrait pas découler de la perte déjà subie. Pour étudier la gestion des positions ouvertes, il faut des informations nouvelles disponibles au bon moment et une distinction nette entre une décision du système et la fin programmée du test.

<a name="chapter-07"></a>

## 7. Comment distinguer un résultat intéressant d’une preuve

![Illustration 7: Comment distinguer un résultat intéressant d’une preuve](figure-07-evidence.svg)

*Illustration 7. Comment distinguer un résultat intéressant d’une preuve.*

D’abord, nous posons une question que l’on peut réfuter. « Le marché A aide parfois » n’a pas de limite claire. « Pour des événements comparables, l’information supplémentaire de A améliore le résultat après les coûts par rapport à la même approche sans A » peut rater le test. Il faut encore décider au préalable ce qui rend les événements comparables et ce que signifie une amélioration. Ce carnet explique le principe sans rendre les critères privés publics.

Ensuite, séparons la période ayant servi à élaborer l’idée de celle qui sert à l’évaluer. Quand on voit un résultat et qu’on ajuste la règle, cette partie des données n’est plus nouvelle. Elle sert encore pour apprendre, mais ne permet plus un test indépendant. Le problème augmente lorsque l’on essaie beaucoup de variantes et que l’on ne parle que de la gagnante. [Bailey et ses coauteurs](https://escholarship.org/uc/item/4w1110bb) étudient le surajustement des tests historiques.

L’indépendance compte aussi. Cinq mouvements successifs autour de la même annonce ne sont pas forcément cinq preuves indépendantes. La réaction de dix actifs à un titre peut beaucoup nous apprendre sur cet événement et très peu sur la réapparition de la relation le mois suivant. Allonger le rapport n’y change rien. Il faut des événements différents, d’autres périodes et des limites d’interprétation explicites.

Nous regardons aussi comment le résultat réagit à un changement d’hypothèses. La conclusion tient-elle avec une moins bonne exécution ? Dépend-elle d’une seule journée exceptionnelle ? Vient-elle d’un marché qui montait tout au long du test ? Quelques mauvaises situations annulent-elles de nombreux petits gains ? L’analyse de sensibilité doit chercher quand l’idée cesse de fonctionner. Ce n’est pas un concours de présentation de tableaux.

Un résultat négatif ou ambigu donne lieu à plusieurs rapports honnêtes. « Cette variante a perdu après coûts dans l’échantillon » est plus précis que « nous manquons de données ». Ces affirmations diffèrent aussi de « le test n’a pas pu être exécuté pour des raisons techniques ». Aucune ne prouve automatiquement que l’idée est impossible ou qu’elle réussira avec quelques retouches. Nous notons ce que la preuve a permis ou non de trancher.

### Ce qui nous convainc moins, et ce qui nous convainc davantage

Une opération rentable, une capture d’écran d’une bonne semaine, un taux de réussite élevé sans la taille des gains et pertes ou un bon résultat sur les données qui ont servi à construire la règle ne nous convainquent guère. Une preuve plus convaincante montrerait ce qui a été choisi pour la comparaison avant le test, inclurait les échecs et tiendrait sur de nouvelles données avec des coûts réalistes. Les conditions peuvent changer même alors.

<a name="chapter-08"></a>

## 8. Trois études de cas publiques

![Illustration 8: Trois études de cas publiques](figure-08-cases.svg)

*Illustration 8. Trois études de cas publiques. Exemple fictif.*

Tous les chiffres ci-dessous sont fictifs. Ils ne constituent ni des extraits du journal privé de NUMFECT, ni des paramètres de stratégie, ni des instructions sur le moment où passer des ordres.

### A. Cryptomonnaies le week-end, pétrole le lundi

Une nouvelle importante tombe le samedi. Le marché des cryptomonnaies est ouvert et baisse. Le pétrole ouvre le lundi au-dessus de la clôture du vendredi. Sur un même graphique, il est facile de dire que les cryptomonnaies « ont devancé » le pétrole. Mais les deux mouvements peuvent provenir de la même information. Nous avons vu les cryptomonnaies réagir en premier parce que ce marché négociait. Les prix pétroliers de cet exemple n’étaient pas disponibles le week-end.

**Question à tester :** après l’ouverture du lundi, le mouvement du week-end des cryptomonnaies ajoute-t-il une information à l’actualité publique et à l’écart d’ouverture lui-même ? Si la plus grande partie du mouvement pétrolier s’est produite entre le vendredi et le lundi, ne l’attribuons pas à une opération ouverte le lundi. Comparons uniquement le mouvement après le premier prix exécutable.

**Ce qui pourrait réfuter l’idée :** une fois l’information commune et les coûts pris en compte, la donnée issue des cryptomonnaies n’améliore pas le résultat. Le graphique peut rester saisissant sans démontrer d’avantage. Une série journalière comme [celle du Brent au comptant de l’EIA](https://www.eia.gov/dnav/pet/hist/rbrteD.htm) donne du contexte, mais ne fixe pas le prix d’exécution d’un instrument particulier.

### B. Électricité moins chère le samedi malgré un vent faible

Imaginons que le prix moyen de l’électricité s’établisse à 400 PLN/MWh pour la livraison vendredi et à 240 PLN/MWh pour samedi. Quelqu’un croit que le vent est forcément revenu. Dans cet exemple, les prévisions continuent d’indiquer un vent faible, mais la demande attendue baisse le week-end. Une autre personne remarque des prix plus bas dans une zone voisine et en fait la cause. Elle pourrait avoir raison, mais les deux prix moyens ne suffisent pas à le savoir.

**Question à tester :** à prévisions de vent et d’ensoleillement comparables, le changement de demande prévue aide-t-il à expliquer l’évolution des prix ? Séparons les prévisions disponibles avant l’enchère, les informations sur les marchés environnants et les données effectives du jour de livraison. Conservons les prix par zone : un lien entre marchés ne suffit pas à en faire des produits identiques ni à donner une cause unique à leurs évolutions.

**Ce qui pourrait réfuter l’idée :** après intégration des autres changements, l’effet week-end disparaît, ou des prévisions similaires donnent des résultats différents lors des séances suivantes. Un seul samedi convaincant n’établit pas une règle. L’étude reste utile même si nous ne faisons qu’observer l’électricité sans jamais simuler une opération.

### C. Un filtre qui évite des pertes et supprime des gains

Imaginons vingt occasions fictives. Sans règle supplémentaire, le résultat est de +12 PLN après coûts. Un filtre en écarte huit, dont certaines perdantes. Les pertes évitées totalisent 9 PLN, mais les gains manqués totalisent 14 PLN. La version filtrée termine à +7 PLN. Une présentation pourrait affirmer à juste titre « le filtre a évité plusieurs pertes » et quand même induire le lecteur en erreur en occultant l’autre moitié.

**Question à tester :** le filtre améliore-t-il ce que nous cherchions à améliorer ? S’il s’agissait du bénéfice, non dans cet exemple. Si nous voulions une baisse maximale du portefeuille plus faible, le résultat final n’y répond pas. Il faut voir comment la valeur du portefeuille a évolué et comparer les risques.

**Ce qui pourrait réfuter l’idée :** le filtre ne fait pas mieux que sauter le même nombre de positions dans des conditions similaires, ou son effet disparaît quand nous répétons le test sur une autre période. Il n’y a alors pas de preuve que le critère de sélection apporte autre chose que le fait de négocier moins.

### Une question commune aux trois cas

Pour chaque cas, écrivez deux phrases : « Que savais-je avant de décider ? » et « Qu’ai-je appris seulement après ? ». Si la deuxième modifie ce que vous prétendez que le système savait plus tôt, corrigez le test. Puis demandez-vous ce qu’aurait donné l’abstention ou une décision plus simple. Ces trois questions décrivent mieux le travail que le seul pourcentage final.

<a name="chapter-09"></a>

## 9. Ce que vous verrez dans les rapports

![Illustration 9: Ce que vous verrez dans les rapports](figure-09-report.svg)

*Illustration 9. Ce que vous verrez dans les rapports.*

Une note publique doit se comprendre sans lire le code. Elle doit répondre à cinq questions :

1. **Qu’avons-nous testé ?** Une question précise, pas une promesse générale d’avantage.
2. **Qu’avons-nous utilisé ?** Données simulées, données historiques ou observations publiques, avec le cas échéant la période et les catégories de coûts.
3. **À quoi avons-nous comparé le résultat ?** Aux liquidités, à une variante plus simple ou à une autre référence appropriée.
4. **Que s’est-il passé et où cela a-t-il échoué ?** Y compris si le résultat est négatif ou non concluant.
5. **Que ne prouve pas ce résultat ?** Une exécution réussie techniquement, un résultat de recherche et une rentabilité réelle sont des affirmations distinctes.

Une note publique pourrait dire : « Nous avons vérifié si une information supplémentaire améliorait une décision rejouée. Une fois pris en compte le délai avant de pouvoir utiliser cette information, l’effet n’a pas résisté aux coûts. Le résultat vaut pour l’échantillon et ne tranche pas ce qui se passe à d’autres périodes. » Cela attire moins l’œil que « nous avons trouvé un avantage », mais indique clairement où nous en sommes.

Nous ne fabriquerons pas un chiffre spectaculaire à partir d’un résultat que personne n’a mesuré. Un test d’une minute rentable sur des prix synthétiques reste un seul test. Le multiplier par le nombre de minutes d’une journée répond à une question arithmétique, pas à ce qui s’est produit sur une journée. Les occasions réellement accessibles, les coûts et les pertes demandent une mesure distincte. Les chiffres hypothétiques ne deviennent pas des promesses publicitaires.

La frontière de ce que nous publions est claire : nous partageons les questions, notre manière d’évaluer les preuves et les résultats appropriés à communiquer, décrits avec précaution. Nous ne diffusons ni code source, ni fichiers privés, ni seuils ou paramètres de décision, ni configurations de portefeuille, ni journaux d’exécution, ni éléments d’authentification, ni liens vers l’infrastructure privée. Le lecteur peut comprendre ce que nous testons sans recevoir les instructions pour reproduire le moteur.

À ce stade, le principal avantage pour l’utilisateur futur est de pouvoir examiner une décision sans ouvrir un compte réel. L’intérêt est tout aussi concret pour le projet : abandonner plus vite les idées faibles et consacrer plus de temps aux expériences qui expliquent quelque chose. C’est un progrès même quand la conclusion la plus importante de la semaine est « nous ne savons pas encore ».

<a name="chapter-10"></a>

## 10. Glossaire et sources

![Illustration 10: Glossaire et sources](figure-10-glossary.svg)

*Illustration 10. Glossaire et sources.*

| Terme | Signification simple |
|---|---|
| Mode simulation | Simulation avec du capital virtuel, sans ordre ni argent réels |
| Cotation | Offre d’achat ou de vente disponible, pas nécessairement le dernier prix négocié |
| Écart acheteur-vendeur | Différence entre les offres d’achat et de vente |
| Glissement | Écart entre le prix d’exécution attendu et le prix obtenu |
| Référence de comparaison | Alternative qui sert à juger un résultat, par exemple rester en liquidités |
| Repli depuis un sommet | Ampleur de la baisse de la valeur du portefeuille depuis un sommet précédent |
| Avance | La mesure dans laquelle l’observation d’un marché éclaire un mouvement ultérieur ailleurs |
| Test indépendant | Évaluation sur des données non utilisées pour sélectionner la règle |
| Prix de référence | Valeur d’observation ou d’évaluation, pas nécessairement disponible pour négocier |

**Pour aller plus loin :** [ENTSO-E : le marché européen à un jour](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/), [EIA : relevés quotidiens du Brent au comptant](https://www.eia.gov/dnav/pet/hist/rbrteD.htm), [Banque nationale de Pologne : calendrier de publication des taux](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/), et [Bailey et ses coauteurs : surajustement des tests historiques](https://escholarship.org/uc/item/4w1110bb). Ce sont des références pédagogiques, pas la liste de nos fournisseurs privés de données ni de nos intégrations actives.

Un bon système doit pouvoir répondre à « pourquoi ? » et à « qu’est-ce que j’ignore ? ». Nous construisons NUMFECT pour que ces réponses accompagnent le résultat.

[NUMFECT sur X](https://x.com/NUMFECT)

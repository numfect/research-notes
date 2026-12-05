# NUMFECT | ¿Qué ha descontado ya el mercado?

[English](README.md) · [Polski](README.pl.md) · **Español** · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**No tener una posición también es una posición.**

NUMFECT es un prototipo para poner a prueba decisiones sin arriesgar dinero real. Esta guía pública explica qué observamos en las criptomonedas, las divisas y los mercados menos seguidos; qué consideramos evidencia y por qué comparamos tomar una posición con quedarse al margen. Todos los ejemplos numéricos son ficticios. No se incluyen código fuente, reglas de ejecución ni resultados privados.

**Tiempo de lectura: unos 30 minutos, con los ejemplos y ejercicios breves.**

### Índice

1. [Qué estamos construyendo y en qué punto estamos](#chapter-01)
2. [Qué seguimos](#chapter-02)
3. [Qué se sabía al tomar la decisión](#chapter-03)
4. [¿Se adelanta un mercado a otro?](#chapter-04)
5. [Qué queda después de costes](#chapter-05)
6. [Cuándo tiene sentido quedarse al margen](#chapter-06)
7. [Cómo distinguimos un resultado interesante de una prueba convincente](#chapter-07)
8. [Tres casos públicos](#chapter-08)
9. [Qué verás en los informes](#chapter-09)
10. [Glosario y fuentes](#chapter-10)

<a name="chapter-01"></a>

## 1. Qué estamos construyendo y en qué punto estamos

![Ilustración 1: Qué estamos construyendo y en qué punto estamos](figure-01-prototype.svg)

*Ilustración 1. Qué estamos construyendo y en qué punto estamos.*

Imagina que abres un gráfico al final del día. Ves dónde cayó el precio, dónde rebotó y dónde «solo había que comprar». Es una descripción fiel del gráfico, pero no de la decisión que había que tomar. Por la mañana no sabías lo que iba a pasar. Cuando viste el cambio, quizá el mercado ya hubiera descontado la mayor parte de la información. El precio de pantalla podía parecer mejor que aquel al que realmente podías comprar. Y, si hubieras entrado, no habrías tenido la certeza de si esperar o salir.

NUMFECT pretende devolvernos a ese momento. Queremos saber qué información había, qué decisión justificaba, qué podía impedir su ejecución y cuánto habría quedado después de los costes. El usuario debería distinguir entre «el sistema detectó una posible oportunidad», «el simulador abrió una posición» y «la posición ganó dinero». Es fácil confundir las tres afirmaciones.

Empezamos con criptomonedas en **modo de simulación**, es decir, con dinero virtual. El prototipo completó un ciclo controlado de compra, venta y contabilización de comisiones. En otra prueba no abrió posiciones en mercados que esa versión no admitía. Son dos logros técnicos distintos: liquidar correctamente y negarse correctamente a operar. Ninguno demuestra que la estrategia sea rentable. Esta guía no ofrece operaciones en vivo, no publica señales ni promete rentabilidad.

El producto debería servir incluso si una estrategia falla. Si la respuesta es «en el gráfico se veía bien, pero la regla pierde después de costes», la prueba ha cumplido su cometido: nos permite descartar la idea sin perder dinero real. Por eso tampoco queremos medir el avance únicamente por la cantidad de indicadores, automatizaciones u operaciones.

Distinguimos tres cosas: una **observación** cuenta qué sucedió; una **prueba** comprueba una explicación; una **conclusión** dice qué resolvió realmente la prueba. Un buen relato no sustituye a una prueba, y que una prueba funcione técnicamente no demuestra que exista una ventaja para operar. Este cuaderno trata de las preguntas y la calidad de la evidencia. La lógica de ejecución, los parámetros y el material de investigación propio siguen siendo privados.

<a name="chapter-02"></a>

## 2. Qué seguimos

![Ilustración 2: Qué seguimos](figure-02-markets.svg)

*Ilustración 2. Qué seguimos.*

| Área | Qué queremos entender | Cómo la tratamos hoy |
|---|---|---|
| Criptomonedas | Cómo se desarrollan los movimientos, cómo cambia la liquidez y qué parte queda tras la reacción inicial | Prioridad actual del prototipo de simulación |
| Divisas (FX) | Cómo afectan a las comparaciones las sesiones, la información común y la moneda de valoración | Línea futura de investigación |
| Energía | Cómo influyen el tiempo meteorológico, la demanda y las restricciones de oferta en la electricidad, el gas y el petróleo | Observación y preguntas para pruebas futuras |
| Emisiones, metales, fletes y agua | Qué miden las series y cuándo ayudan a explicar otro mercado | Observación; un dato publicado no es necesariamente un precio al que se pueda operar |

### Criptomonedas: gráficos parecidos no significan mercados idénticos

Cuando un criptoactivo importante se mueve, muchos otros pueden reaccionar casi a la vez. No nos interesa contar cuántas líneas se parecen. Queremos distinguir un movimiento común de un mercado que de verdad se adelanta a otro. Un activo más pequeño puede mostrar un cambio porcentual mayor y tener menos liquidez. Si una sola operación pequeña actualizó el último precio, el gráfico puede sugerir una oportunidad que una orden mayor no podría aprovechar.

También nos fijamos en **la moneda en la que se mide el resultado**. Un activo puede ganar valor en eslotis polacos y perderlo respecto del activo con el que se compró. Si la pregunta es «¿cuánto vale mi posición ahora en PLN?», importa su valoración en eslotis. Si es «¿este intercambio me dejó con más unidades de la moneda inicial?», importa el par de negociación. Las respuestas pueden ser distintas y las dos correctas.

### Divisas: ¿movimiento de una moneda o cambio de las condiciones?

Dos pares pueden reaccionar de manera parecida porque comparten moneda o porque ambos mercados reciben la misma noticia macroeconómica. Queremos distinguirlo del caso en que la observación del primer mercado ayuda a anticipar un movimiento posterior del segundo. Hace falta comparar periodos equivalentes, fijar un comienzo inequívoco y comprobar qué se sabía entonces.

Un tipo de referencia permite valorar una cartera, pero no equivale a una oferta de compra o venta disponible cuando se tomó la decisión. No se puede valorar una entrada matinal a un tipo publicado después y fingir que el sistema lo conocía. Los informes deben distinguir entre un cambio utilizado a efectos contables y los datos de mercado que sirven para reproducir una decisión. El Banco Nacional de Polonia explica su [calendario de publicación de tipos de cambio](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/).

### Energía: el mundo físico está reflejado en el precio

El precio de electricidad de un día de entrega puede depender de la demanda prevista, la generación disponible, el tiempo meteorológico y la capacidad de transporte de la red. No es simplemente otra vela que colocar junto al gráfico de una criptomoneda. Con los datos del mercado del día siguiente separamos el día de entrega del momento de publicación de la subasta. «¿Qué podía saber el sistema antes de la subasta?» no es lo mismo que «¿qué tiempo hizo realmente?». [ENTSO-E](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/) amplía la información sobre el acoplamiento europeo de mercados del día siguiente.

En petróleo y gas distinguimos un sobresalto provocado por las noticias de una restricción de oferta confirmada. Una hipótesis es que el movimiento tiene más probabilidades de continuar si persiste el problema físico. Pero hay una razón por la que esto podría no servir: cuando la restricción se confirma en público, las expectativas sobre su magnitud pueden estar ya en el precio. Las dos cosas pueden ser ciertas. Comparar episodios semejantes permite comprobar si queda movimiento de manera regular tras la confirmación.

### Mercados menos seguidos: un índice informa, pero no pone una orden

Un índice de fletes informa sobre el coste del transporte en un segmento. No da un precio único para toda carga y ruta. Un índice de agua describe una parte definida del mercado, no el precio universal del agua. Un contrato sobre una materia prima, un índice y un producto cotizado que da exposición a esa misma materia prima pueden tener distintos precios y reaccionar de forma diferente. Una divergencia no significa automáticamente que un dato esté mal. Primero hay que averiguar qué mide cada serie.

Si una serie sigue el calendario de sesiones y otra se actualiza cada semana, arrastrar la última observación no genera un dato nuevo. Cuando cambia el vencimiento, hay que aclarar si se está comparando el mismo contrato o una serie empalmada según una regla explícita. Estas series ayudan a hacer mejores preguntas. No demuestran una ganancia en una posición cuya evolución nunca se simuló.

### Cómo leer este mapa

Es un mapa de intereses de investigación, no un catálogo de prestaciones terminadas. Que un mercado nos interese no significa que dispongamos de datos de calidad suficiente, que podamos operar o que hayamos encontrado una ventaja. Comprobamos cada punto por separado. A veces un mercado interesa justamente porque ayuda a explicar un movimiento en otro, aunque nunca vaya a ser objeto de una operación simulada.

<a name="chapter-03"></a>

## 3. Qué se sabía al tomar la decisión

![Ilustración 3: Qué se sabía al tomar la decisión](figure-03-clock.svg)

*09:10 es la entrada ficticia. La subida hasta 108 ocurrió antes.*

Un gráfico puede esconder varios relojes. El primero indica cuándo ocurrió el hecho. El segundo, cuándo se hizo público. El tercero, cuándo estuvo disponible una cotización realmente utilizable. Si la fuente se retrasa o revisa los datos después de su publicación, además tenemos que distinguir entre la versión disponible entonces y la que se ve ahora.

**Ejemplo ficticio:** el mercado A empieza a subir a las 09:00. La noticia pública aparece a las 09:04. La primera cotización utilizable de B se conoce a las 09:10. Para entonces B ha pasado de 100 a 108; a las 09:30 está en 109. Si examinamos una decisión posterior a la noticia, el tramo de 100 a 108 no es nuestro resultado. Desde la entrada disponible, el precio solo sube 1, cerca del 0,93 % antes de costes. Si la oferta de venta disponible es todavía más alta, queda menos.

No significa que el movimiento de A no importe. Puede servir a alguien con una regla distinta, una fuente más rápida u otro instrumento. Significa que no podemos tomar prestada una entrada anterior y mejor y atribuírnosla al evaluar una decisión posterior.

Una vela tiene su propia trampa. Conocer el máximo y el mínimo de una barra no basta para saber cuál ocurrió primero. Si tocar esos niveles podía dar desenlaces opuestos, no podemos escoger el que nos favorece sin justificarlo. Datos mejores pueden resolverlo. Sin ellos, un intervalo de resultados o una posición que se declara sin resolver son alternativas honestas.

**Prueba:** el último negocio de B se hizo a 108, pero la primera oferta a la que podías comprar era 108,50. A las 09:30 podías vender a 108,70, no a 109. ¿Qué queda? Solo 0,20 por unidad antes de comisiones, no 1,00. Si el coste de entrada y salida es 0,25 por unidad, la posición pierde. Es la diferencia entre mirar un gráfico y modelar un resultado ejecutable.

El tiempo meteorológico ofrece otro ejemplo. Para evaluar una decisión anterior a la subasta eléctrica, compara la previsión disponible entonces con el precio posterior. No sustituyas aquella previsión por la generación medida ni por un pronóstico mejorado que salió al día siguiente. Lo que ocurrió ayuda a explicar el desenlace; no se puede trasladar hacia atrás y presentar como conocimiento previo.

<a name="chapter-04"></a>

## 4. ¿Se adelanta un mercado a otro?

![Ilustración 4: ¿Se adelanta un mercado a otro?](figure-04-lead-lag.svg)

*① Causa común. ② A se adelanta a B: otra hipótesis que necesita pruebas.*

Una dirección parecida no demuestra que el mercado A dirija el mercado B. Dos precios pueden subir juntos porque cambian las expectativas, se modifica la tolerancia al riesgo o ambos reciben la misma noticia. También pueden moverse al unísono solo durante cierto periodo. La relación puede invertirse cuando varía la liquidez o cobra importancia otra información.

En esta guía, **adelantarse** equivale a una pregunta práctica: una vez observado A, ¿podemos identificar en B un movimiento que todavía no se ha producido y al que se pueda acceder a un precio realista? Que los datos de A tengan una hora anterior no basta. Si un mercado opera el fin de semana y el otro abre el lunes, la ventaja temporal puede ser solo un efecto del calendario.

La dirección y la proporcionalidad tampoco son lo mismo. «A subió un 1 % y B subió un 2 %» no establece una relación de dos a uno. Habría que ver si se repite con movimientos menores o mayores, caídas, sesiones tranquilas y distintos tipos de noticia. Si una relación aparece únicamente en un tipo de situación, aún puede ser interesante. No podemos llamarla universal.

Una referencia útil es qué se podía inferir solo de B. Si los dos métodos se comportan de forma parecida, la información añadida puede sonar impresionante y no aportar nada en la práctica. Si la diferencia se esfuma al incluir retrasos y costes, ya tenemos una respuesta a la pregunta de si la información era útil para operar.

**Prueba:** tienes seis episodios en los que A reaccionó primero. En cuatro, los dos mercados recibieron la misma noticia mientras B estaba cerrado. En los otros dos, B estaba abierto. ¿Cuáles son mejor punto de partida para investigar un adelanto? Los dos del mercado abierto, aunque son demasiado pocos para sostener una afirmación fuerte. Los otros cuatro pueden enseñarnos cómo influyen distintos horarios. No hay que tirarlos: hay que etiquetarlos bien.

El método de investigación puede pasar de las criptomonedas a las divisas y la energía: vigila el reloj, compara con una alternativa sencilla, cuenta los costes y busca un contraejemplo. No damos por hecho que las reglas específicas viajen con él. Tener una ventaja en un sitio no justifica aplicar la misma decisión en todos.

<a name="chapter-05"></a>

## 5. Qué queda después de costes

![Ilustración 5: Qué queda después de costes](figure-05-after-costs.svg)

*Movimiento del gráfico → diferencia entre precios ejecutables → resultado tras comisiones. Datos ficticios.*

En un gráfico destaca el cambio de precio. El resultado depende también de la brecha entre el precio de compra y el de venta, las comisiones y el tamaño de la orden. El **diferencial** es la distancia entre la mejor oferta de compra y la mejor de venta. El **deslizamiento** es la diferencia entre el precio de ejecución esperado y el disponible u obtenido en esas condiciones. La **liquidez** no dice solo si alguien opera, sino cuánto se puede comprar o vender sin mover materialmente el precio.

**Ejemplo ficticio en PLN:** el gráfico sugiere comprar a 100 y vender a 102. Las ofertas ejecutables indican comprar a 100,60 y vender a 101,40. Dos eslotis se convierten en ochenta céntimos. Si la comisión conjunta es de noventa céntimos, el resultado es **−0,10 PLN**, aunque subió el gráfico. La diferencia entre los datos del gráfico y los precios disponibles ya está incorporada en los precios de ejecución estimados. No la descontamos otra vez como otro coste.

| Qué medimos | Valor ficticio | Qué nos dice |
|---|---:|---|
| Diferencia entre precios del gráfico | +2,00 PLN | Movimiento de referencia, no resultado de una operación |
| Diferencia entre venta y compra ejecutables | +0,80 PLN | Resultado antes de comisiones |
| Comisiones totales | −0,90 PLN | Coste de las dos partes de la operación |
| Resultado después de comisiones | **−0,10 PLN** | Lo que deja el modelo tras liquidar la posición |

Un ejemplo sencillo omite algunos costes. La financiación de un instrumento puede depender del tiempo que se mantenga. Si cambia el vencimiento del contrato, separa el movimiento del mercado del efecto de pasar de un contrato a otro. Si calculamos en PLN pero operamos en otra moneda, la rentabilidad propia de la posición puede diferir del cambio de valoración en PLN. Cada componente pertinente debe figurar por separado.

Es importante comparar la misma escala. El beneficio de una sola operación no compensa por sí solo la pérdida de toda una cartera. Una comisión fija puede ser pequeña para una compra grande y significativa para una pequeña. A su vez, una orden grande puede ejecutarse peor. «Una posición mayor gana el mismo porcentaje» y «más operaciones generan beneficios proporcionales» son supuestos, no hallazgos.

Un modelo puede descontar comisiones hasta el último céntimo. La mayor incertidumbre quizá sea si el volumen elegido se habría ejecutado al precio de entrada propuesto. Si solo conocemos el último precio negociado, deberíamos mostrar cómo empeora el resultado con una peor ejecución o declarar que los datos no resuelven la cuestión. Más decimales no hacen más fiable una entrada supuesta.

**Prueba:** una estrategia gana ocho veces 1 PLN y pierde dos veces 5 PLN. ¿Un 80 % de aciertos implica beneficio? No: 8 PLN menos 10 PLN son **−2 PLN** antes de comisiones. Junto al porcentaje de aciertos, un informe necesita el tamaño de las ganancias y las pérdidas y la magnitud de las caídas durante el periodo.

<a name="chapter-06"></a>

## 6. Cuándo tiene sentido quedarse al margen

![Ilustración 6: Cuándo tiene sentido quedarse al margen](figure-06-no-trade.svg)

*Ilustración 6. Cuándo tiene sentido quedarse al margen.*

No tener posición es un resultado, pero no todos los casos significan lo mismo. Si el sistema tenía datos válidos que no justificaban entrar, decidió permanecer fuera. Si no había cotización actual, faltaban datos. Si el mercado no estaba admitido o falló un control técnico, hubo un bloqueo. Para la cartera, los tres casos pueden parecer idénticos por un momento. Para el aprendizaje, son distintos.

| Qué pasó | Qué significa «no hubo operación» |
|---|---|
| Había información, pero no justificaba entrar | Decisión deliberada de quedarse al margen |
| Faltaba una cotización actual o un dato importante | No se evaluó la oportunidad: datos insuficientes |
| El instrumento no era compatible o falló un control | Bloqueo técnico, no señal de mercado |
| Se intentó entrar, pero la orden no se ejecutó al precio disponible | No se ejecutó: no contamos una operación ficticia |

Al evaluar una regla para omitir entradas, no nos fijamos solo en las pérdidas evitadas. Contamos además los beneficios que se dejaron pasar. Si una regla quita una pérdida de 8 PLN pero omite tres ganancias de 4 PLN, reduce el resultado en 4 PLN en este ejemplo simplificado. No por eso será necesariamente inútil. Quizá redujo el riesgo en condiciones especialmente difíciles. Habría que describir ese efecto como tal, sin llamarlo una mejora de rentabilidad.

Ayudan tres comparaciones: conservar efectivo, usar el mismo método sin el filtro añadido y aplicar una referencia sencilla para el mismo mercado. El efectivo indica si actuar aportó algo. La versión sin filtrar ayuda a evaluar si el filtro mejoró el proceso. Una referencia simple muestra si lo complejo aporta algo frente a lo elemental. Todas deben emplear periodos equivalentes, riesgo comparable y un tratamiento coherente de los costes.

Una vez abierta la posición, la pregunta cambia. Al entrar, preguntamos si hay una oportunidad justificada. Más tarde, si sigue vigente la razón original. Es una línea de investigación, no una afirmación de que esa función exista ya. Sobre todo, «se recuperará» no debería desprenderse de cuánto ha perdido la posición. Para estudiar cómo se gestionan posiciones abiertas, necesitamos información nueva disponible en el momento y distinguir entre lo que decidió el sistema y el final programado de la prueba.

<a name="chapter-07"></a>

## 7. Cómo distinguimos un resultado interesante de una prueba convincente

![Ilustración 7: Cómo distinguimos un resultado interesante de una prueba convincente](figure-07-evidence.svg)

*Ilustración 7. Cómo distinguimos un resultado interesante de una prueba convincente.*

En primer lugar, formulamos una pregunta que pueda recibir un no. «El mercado A a veces ayuda» no tiene un límite claro. «En acontecimientos comparables, añadir información de A mejora el resultado tras costes respecto del mismo enfoque sin A» sí puede fallar. Aún hay que fijar de antemano qué episodios son comparables y qué significa mejorar. Este cuaderno explica el principio sin publicar criterios privados.

Después separamos el periodo que sirvió para desarrollar la idea del que se usa para juzgarla. Una vez visto el resultado y ajustada la regla, esa parte de los datos ha dejado de ser nueva. Todavía ayuda a aprender, pero ya no constituye una prueba independiente. El problema crece si se ensayan muchas versiones y solo se habla de la ganadora. [Bailey y sus coautores](https://escholarship.org/uc/item/4w1110bb) tratan el sobreajuste en las pruebas históricas.

La independencia también importa. Cinco movimientos seguidos alrededor de una misma noticia pueden no equivaler a cinco pruebas independientes. Que diez activos reaccionen a un titular puede contar mucho sobre ese episodio y muy poco sobre si la relación reaparecerá el mes siguiente. Un informe más largo no lo arregla. Hacen falta episodios diferentes, otros periodos y límites claros para las inferencias.

Comprobamos, además, cómo responde el resultado al cambiar los supuestos. ¿Aguanta una ejecución peor? ¿Depende de un solo día excepcional? ¿Provino de un mercado alcista durante todo el periodo? ¿Unos pocos malos casos borran muchas pequeñas ganancias? El análisis de sensibilidad debe buscar cuándo deja de funcionar la idea. No es una competición por la tabla más bonita.

Un desenlace negativo o incierto admite distintas conclusiones honestas. «Esta versión perdió después de costes en esta muestra» es más específico que «no hay suficientes datos». Ambas son distintas de «la prueba no pudo ejecutarse por razones técnicas». Ninguna demuestra automáticamente que la idea sea imposible o que vaya a funcionar con unos ajustes. Registramos qué despejó la evidencia y qué no.

### Qué nos convence menos y qué nos convence más

Una operación rentable, una captura de una buena semana, una tasa alta de aciertos sin importes de ganancias y pérdidas o un gran resultado con los mismos datos utilizados para construir la regla no nos convence mucho. Nos convencería más saber qué se comparaba antes de ver los datos, poder examinar los casos fallidos y observar que el resultado resiste datos nuevos y costes realistas. Incluso así, las condiciones pueden cambiar.

<a name="chapter-08"></a>

## 8. Tres casos públicos

![Ilustración 8: Tres casos públicos](figure-08-cases.svg)

*Ilustración 8. Tres casos públicos. Ejemplo ficticio.*

Las cifras de los siguientes escenarios son inventadas. No proceden del diario privado de NUMFECT, no configuran una estrategia ni indican cuándo poner una orden.

### A. Criptomonedas el fin de semana, petróleo el lunes

El sábado se conoce un hecho importante. El mercado de criptomonedas está abierto y baja. El lunes, el petróleo abre por encima del cierre del viernes. Juntos en un gráfico, es fácil decir que las criptomonedas «se adelantaron» al petróleo. Pero ambos movimientos podrían provenir de la misma noticia. Vimos primero la reacción de las criptomonedas porque ese mercado operaba; en cambio, los precios de petróleo del ejemplo no estaban disponibles en el fin de semana.

**Pregunta para poner a prueba:** tras la apertura del lunes, ¿añade algo el movimiento del fin de semana más allá de la información pública y del propio hueco de apertura? Si casi todo el movimiento del petróleo ocurrió entre el viernes y el lunes, no se lo atribuyas a una operación abierta el lunes. Compara solo lo que queda desde el primer precio ejecutable.

**Qué podría refutarlo:** una vez incluidos la información común y los costes, observar las criptomonedas no mejora el resultado. El gráfico puede parecer impactante y no demostrar ninguna ventaja. Las observaciones diarias, como la [serie del Brent al contado de la EIA](https://www.eia.gov/dnav/pet/hist/rbrteD.htm), dan contexto, pero no establecen el precio de ejecución de un instrumento concreto.

### B. Electricidad más barata el sábado pese al poco viento

Imagina que el precio medio de electricidad es 400 PLN/MWh para la entrega del viernes y 240 PLN/MWh para la del sábado. Alguien da por hecho que volvió el viento. En este ejemplo, el pronóstico sigue indicando poco viento, pero baja la demanda esperada del fin de semana. Otra persona ve un precio menor en una zona vecina y lo señala como causa. Podría tener razón, pero esas dos medias no nos lo dicen.

**Pregunta para poner a prueba:** si las previsiones de viento y sol son parecidas, ¿ayuda el cambio en la demanda esperada a explicar el cambio de precio? Separa lo previsto antes de la subasta, la información sobre mercados cercanos y el dato real del día de entrega. Mantén separados los precios de distintas zonas: una conexión no implica que sean productos idénticos o que todos los movimientos tengan la misma causa.

**Qué podría refutarlo:** después de incorporar otros cambios, desaparece el efecto de fin de semana, o a previsiones parecidas les siguen resultados distintos en sesiones posteriores. Un sábado convincente no establece una regla. El estudio puede seguir siendo útil aunque solo observemos la electricidad y nunca simulemos una operación en ella.

### C. Un filtro que evita pérdidas y quita ganancias

Imagina veinte oportunidades ficticias. Sin otra regla, el resultado es +12 PLN tras costes. Con un filtro se omiten ocho posiciones, entre ellas algunas que habrían perdido. Las pérdidas evitadas suman 9 PLN, pero las ganancias omitidas suman 14 PLN. La versión filtrada acaba en +7 PLN. Una presentación podría decir con verdad «el filtro evitó varias pérdidas» y aun así inducir a error al omitir la otra mitad.

**Pregunta para poner a prueba:** ¿mejora el filtro aquello que queríamos mejorar? Si era el beneficio, no en este ejemplo. Si queríamos un descenso máximo menor desde máximos anteriores, el resultado final no basta. Hay que ver cómo cambió el valor de la cartera y comparar el riesgo.

**Qué podría refutarlo:** el filtro no supera a omitir el mismo número de posiciones en condiciones comparables o el efecto desaparece al repetir la prueba en otro periodo. Entonces no hay evidencia de que esa regla de selección aporte nada más allá de operar menos.

### Una pregunta para los tres casos

En cada caso escribe dos frases: «¿Qué sabía antes de la decisión?» y «¿Qué aprendí solo después?». Si la segunda altera lo que afirmas que el sistema sabía antes, hay que corregir la prueba. Pregunta después qué habría pasado si no hubieras hecho nada o hubieras decidido de manera más simple. Esas tres preguntas describen mejor el trabajo que el porcentaje final.

<a name="chapter-09"></a>

## 9. Qué verás en los informes

![Ilustración 9: Qué verás en los informes](figure-09-report.svg)

*Ilustración 9. Qué verás en los informes.*

Una nota pública debe entenderse sin leer el código. Tiene que responder a cinco preguntas:

1. **¿Qué probamos?** Una pregunta concreta, no una promesa genérica de ventaja.
2. **¿Qué utilizamos?** Datos simulados, históricos u observaciones públicas; y, cuando importe, periodo y categorías de costes.
3. **¿Con qué comparamos?** Efectivo, una versión más sencilla u otra referencia apropiada.
4. **¿Qué salió y dónde falló?** Incluidos los resultados negativos o no concluyentes.
5. **¿Qué no demuestra?** Una ejecución técnica correcta, un hallazgo de investigación y rentabilidad real son afirmaciones distintas.

Una nota podría decir: «Probamos si una fuente adicional mejoró una decisión reproducida. Tras contabilizar el retraso hasta poder utilizar esa información, el efecto no aguantó los costes. El resultado corresponde a esta muestra y no resuelve qué ocurre en otros periodos». Es menos vistoso que «encontramos una ventaja», pero indica con claridad dónde estamos.

No fabricaremos una cifra llamativa a partir de un resultado que nadie midió. Una prueba de un minuto rentable con precios sintéticos sigue siendo una sola prueba. Multiplicarla por los minutos del día resuelve una cuenta aritmética, no cuenta lo que sucedió en una jornada. Las oportunidades operables, costes y pérdidas necesitan otra medición. No convertimos cifras hipotéticas en promesas comerciales.

El límite de publicación es claro: compartimos preguntas, cómo evaluamos la evidencia y, si conviene hacerlos públicos, hallazgos descritos con cautela. No compartimos código fuente, archivos privados, umbrales o configuraciones de decisión, configuración de carteras, registros de ejecución, credenciales ni enlaces a la infraestructura privada. Se puede entender qué probamos sin recibir instrucciones para recrear el motor.

En esta etapa, el principal valor para un futuro usuario es poder inspeccionar una decisión sin abrir una cuenta real. Para el proyecto, el beneficio también es concreto: podemos dejar antes las ideas débiles y concentrarnos en experimentos que explican algo. Eso cuenta como avance aunque la conclusión más importante de la semana sea «aún no lo sabemos».

<a name="chapter-10"></a>

## 10. Glosario y fuentes

![Ilustración 10: Glosario y fuentes](figure-10-glossary.svg)

*Ilustración 10. Glosario y fuentes.*

| Término | Significado sencillo |
|---|---|
| Simulación de operaciones | Simulación con capital virtual, sin órdenes ni dinero reales |
| Cotización | Oferta de compra o venta disponible, no necesariamente el último precio negociado |
| Diferencial | Distancia entre las ofertas de compra y venta |
| Deslizamiento | Diferencia entre el precio esperado de ejecución y el obtenido |
| Referencia comparativa | Alternativa con la que se juzga un resultado, como mantener efectivo |
| Descenso desde el máximo | Cuánto cayó el valor de la cartera desde un máximo anterior |
| Adelanto | Si observar un mercado ayuda a evaluar un movimiento posterior de otro |
| Prueba independiente | Evaluación con datos que no sirvieron para elegir la regla |
| Precio de referencia | Valor de observación o valoración, no necesariamente disponible para ejecutar |

**Lecturas:** [ENTSO-E: el mercado europeo del día siguiente](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/), [EIA: observaciones diarias del Brent al contado](https://www.eia.gov/dnav/pet/hist/rbrteD.htm), [Banco Nacional de Polonia: calendario de publicación de tipos de cambio](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/) y [Bailey y coautores: sobreajuste en pruebas históricas](https://escholarship.org/uc/item/4w1110bb). Son referencias educativas, no una lista de nuestros proveedores de datos o integraciones activas.

Un buen sistema debería contestar «¿por qué?» y «¿qué no sé?». Construimos NUMFECT para que esas dos respuestas se vean junto al resultado.

[NUMFECT en X](https://x.com/NUMFECT)

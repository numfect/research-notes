# NUMFECT | Piyasa neleri çoktan fiyatladı?

[English](README.md) · [Polski](README.pl.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · **Türkçe** · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**Pozisyon almamak da bir pozisyondur.**

NUMFECT, gerçek parayı riske atmadan kararları sınamaya yönelik bir prototiptir. Bu herkese açık rehberde kripto, döviz ve daha az takip edilen piyasalarda neleri izlediğimizi, neyi kanıt saydığımızı ve bir pozisyon almayı neden piyasanın dışında kalmakla karşılaştırdığımızı açıklıyoruz. Aşağıdaki sayısal örneklerin tümü kurgudur. Rehberde kaynak kod, işlem yürütme kuralları veya özel test sonuçları bulunmaz.

**Okuma süresi: örnekler ve kısa alıştırmalar dâhil yaklaşık 30 dakika.**

### İçindekiler

1. [Ne geliştiriyoruz, hangi aşamadayız?](#chapter-01)
2. [Neleri takip ediyoruz?](#chapter-02)
3. [Karar verildiğinde neler biliniyordu?](#chapter-03)
4. [Bir piyasa diğerine öncülük eder mi?](#chapter-04)
5. [Maliyetlerden sonra ne kalır?](#chapter-05)
6. [Piyasa dışında kalmak ne zaman mantıklı?](#chapter-06)
7. [İlginç bir sonuçla kanıtı nasıl ayırıyoruz?](#chapter-07)
8. [Herkese açık üç örnek olay](#chapter-08)
9. [Raporlarımızda neler göreceksiniz?](#chapter-09)
10. [Terimler ve kaynaklar](#chapter-10)

<a name="chapter-01"></a>

## 1. Ne geliştiriyoruz, hangi aşamadayız?

![Görsel 1: Ne geliştiriyoruz, hangi aşamadayız?](figure-01-prototype.svg)

*Görsel 1. Ne geliştiriyoruz, hangi aşamadayız?.*

Akşam bir grafik açtığınızı düşünün. Fiyatın nerede düştüğünü, nerede toparlandığını ve nerede “tek yapmanız gerekenin almak olduğunu” görebilirsiniz. Bu, grafiği doğru anlatır; kararı değil. Sabah sonrasında neler olacağını bilmiyordunuz. Değişikliği gördüğünüzde piyasa bilginin çoğunu çoktan fiyatlamış olabilir. Ekrandaki fiyat, gerçekten alım yapabileceğiniz fiyattan daha iyi görünebilir. Pozisyona girseydiniz de beklemek mi çıkmak mı gerektiğini kesin bilemezdiniz.

NUMFECT bizi o ana geri götürmek için geliştiriliyor. O sırada hangi bilginin mevcut olduğunu, bunun hangi kararı desteklediğini, işlemin gerçekleşmesini neyin engelleyebileceğini ve masraflardan sonra geriye ne kalacağını görmek istiyoruz. Kullanıcı “sistem olası bir fırsat gördü”, “simülatör pozisyon açtı” ve “pozisyon para kazandırdı” ifadelerini ayırt edebilmeli. Bu üç ifade kolayca birbirine karışıyor.

Şimdilik kriptoyla, **sanal işlem** modunda, yani sanal parayla yapılan simülasyonla başlıyoruz. Prototip, alış, satış ve komisyon muhasebesinden oluşan kontrollü bir çevrimi tamamladı. Ayrı bir testte ise o sürümün desteklemediği piyasalarda pozisyon açmadı. Bunlar iki ayrı teknik başarı: işlemi doğru hesaplamak ve gerektiğinde işlem açmamak. Hiçbiri bir stratejinin kârlı olduğunu kanıtlamaz. Bu rehber gerçek parayla işlem sunmaz, sinyal yayımlamaz ve getiri vaat etmez.

Nihai ürün, strateji başarısız olduğunda da işe yaramalı. Sonuç “grafikte iyi görünüyordu, ama kural maliyetlerden sonra zarar ediyor” ise test yine görevini yapmıştır. Gerçek para kaybetmeden bir fikri elememizi sağlamıştır. Bu yüzden ilerlemeyi yalnızca yeni gösterge, otomasyon veya işlem sayısıyla ölçmek istemiyoruz.

Üç şeyi birbirinden ayırıyoruz: **gözlem** ne olduğunu söyler; **test** bir açıklamayı sınar; **sonuç** testin aslında neyi ortaya koyduğunu belirtir. İyi bir hikâye testin, teknik olarak başarılı bir test de işlem avantajının yerini tutmaz. Bu araştırma notları sorulara ve kanıt standartlarına odaklanır. İşlem yürütme mantığı, parametreler ve özel araştırma materyalleri paylaşılmaz.

<a name="chapter-02"></a>

## 2. Neleri takip ediyoruz?

![Görsel 2: Neleri takip ediyoruz?](figure-02-markets.svg)

*Görsel 2. Neleri takip ediyoruz?.*

| Alan | Neyi anlamak istiyoruz? | Bugün nasıl ele alıyoruz? |
|---|---|---|
| Kripto | Hareketlerin nasıl geliştiğini, likiditenin nasıl değiştiğini ve ilk tepkiden sonra hareketin ne kadarının kaldığını | Sanal işlem prototipinin mevcut odağı |
| Döviz (FX) | İşlem seanslarının, ortak bilgilerin ve raporlama para biriminin karşılaştırmaları nasıl etkilediğini | Gelecekteki bir araştırma alanı |
| Enerji | Hava koşullarının, talebin ve arz kısıtlarının elektrik, doğal gaz ve petrol fiyatlarını nasıl etkilediğini | Gözlem ve ileride sınanacak sorular |
| Emisyonlar, metaller, navlun ve su | Farklı serilerin neyi ölçtüğünü ve başka bir piyasayı açıklamaya ne zaman yardımcı olduğunu | Gözlem; yayımlanan her değer işlem yapılabilir bir fiyat değildir |

### Kripto: Benzer grafikler, aynı piyasalar demek değildir

Büyük bir kripto varlığı hareket ettiğinde diğer birçok varlık yaklaşık aynı anda tepki verebilir. Kaç çizginin birbirine benzediğiyle ilgilenmiyoruz. Ortak bir hareketi, bir piyasanın gerçekten diğerinden önce hareket ettiği durumdan ayırmak istiyoruz. Daha küçük bir varlık daha büyük yüzdelik hareket sergileyebilirken daha az likidite sunabilir. Son fiyatı tek bir küçük işlem güncellediyse grafik, daha büyük bir emrin yararlanamayacağı bir fırsat izlenimi verebilir.

Ayrıca **sonucun hangi para biriminde ölçüldüğüne** bakıyoruz. Bir varlık, onu satın almak için kullanılan varlığa göre düşerken Polonya zlotisi cinsinden değer kazanabilir. Soru “Pozisyonum şu anda PLN cinsinden ne ediyor?” ise zloti cinsinden değerleme önemlidir. Soru “Bu alım satım başlangıçtaki para biriminden daha çok birim elde etmemi sağladı mı?” ise işlem çifti önemlidir. Yanıtlar farklı olabilir ve ikisi de doğru olabilir.

### Döviz: Para birimi mi hareket etti, koşullar mı değişti?

İki çift ortak bir para birimini içerdikleri veya iki piyasa da aynı makroekonomik haberi aldığı için benzer tepkiler verebilir. Bunu, ilk piyasadaki gözlemin ikincideki daha sonraki hareketi tahmin etmeye yardımcı olduğu durumdan ayırmak istiyoruz. Bunun için uyumlu zaman aralıkları, açık bir başlangıç noktası ve hangi bilginin zaten bilindiğinin kontrolü gerekir.

Referans kur portföyü değerlemek için yararlı olabilir, ancak karar sırasında elde edilebilen alış veya satış kotasyonuyla aynı şey değildir. Sabahki bir işlemi daha sonra yayımlanmış kurla değerleyip sistemin o kuru önceden bildiğini varsayamazsınız. Raporlarımız, muhasebe için kullanılan kuru bir kararın yeniden oynatılmasında kullanılan piyasa verilerinden ayırmalıdır. Polonya Merkez Bankası [döviz kuru yayımlama takvimini](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/) açıklıyor.

### Enerji: Fiziksel dünya fiyatın içindedir

Belirli bir teslimat gününe ait elektrik fiyatları beklenen talebe, kullanılabilir üretime, hava koşullarına ve iletim kapasitesine bağlı olabilir. Bu, kripto grafiğinin yanına konulacak sıradan bir mum grafiği değildir. Gün öncesi verilerinde teslimat gününü ihale sonucunun yayımlandığı andan ayırıyoruz. “Sistem ihale öncesinde ne bilebilirdi?” sorusu “Hava gerçekte nasıldı?” sorusuyla aynı değildir. Avrupa gün öncesi piyasalarının birbirine bağlanması hakkında [ENTSO-E](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/) daha fazla bilgi sunuyor.

Petrol ve doğal gazda haber şokunu, doğrulanmış bir arz kısıtından ayırıyoruz. Bir hipoteze göre fiziksel sorun sürdüğü müddetçe hareketin devam etmesi daha olasıdır. Bunun işe yaramayabileceği bir neden de vardır: Kısıt kamuya açık biçimde doğrulanana dek kapsamına ilişkin beklentiler çoktan fiyata yansımış olabilir. İkisi de doğru olabilir. Doğrulamadan sonra düzenli olarak bir hareket payı kalıp kalmadığını benzer olayları karşılaştırarak anlayabiliriz.

### Daha az izlenen piyasalar: Endeks bilgi verir, emir vermez

Navlun endeksi, belirli bir segmentteki taşıma maliyetlerini gösterebilir. Her yük ve güzergâh için geçerli tek bir fiyat değildir. Su endeksi ise suyun evrensel fiyatını değil, piyasanın tanımlanmış bir kısmını gösterir. Bir emtia sözleşmesinin, bir endeksin ve aynı emtiaya maruziyet sağlayan borsada işlem gören bir ürünün fiyatları ve davranışları farklı olabilir. Fark bulunması otomatik olarak hatalı veri anlamına gelmez. Önce her serinin neyi ölçtüğünü anlayın.

Serilerden biri borsa seanslarını izlerken diğeri haftalık güncelleniyorsa son değeri sonraki dönemlere taşımak yeni veri yaratmaz. Vade ayı değiştiğinde aynı sözleşmeyi mi yoksa açıkça tanımlanmış bir kurala göre birleştirilmiş bir seriyi mi karşılaştırdığınızı belirtin. Bu seriler daha iyi sorular sormamıza yardım edebilir. Yeniden oynatılmamış bir pozisyondan kâr elde edildiğini gösteremezler.

### Bu haritayı nasıl okumalı?

Bu, tamamlanmış işlevlerin kataloğu değil, araştırma ilgi alanlarının haritasıdır. Bir piyasayla ilgilenmemiz yeterince kaliteli verimiz olduğu, emir verebildiğimiz veya bir avantaj bulduğumuz anlamına gelmez. Bunların her birini ayrı denetleriz. Bir piyasa, hiç sanal işleme konu olmasa bile başka yerdeki bir hareketi açıklamaya yardımcı olduğu için ilginç olabilir.

<a name="chapter-03"></a>

## 3. Karar verildiğinde neler biliniyordu?

![Görsel 3: Karar verildiğinde neler biliniyordu?](figure-03-clock.svg)

*Varsayımsal giriş saati 09:10. Fiyatın 108’e yükselişi daha önce gerçekleşti.*

Tek bir grafik birkaç ayrı zaman bilgisini saklayabilir. Birincisi olayın ne zaman gerçekleştiğidir. İkincisi bilginin ne zaman kamuya açıldığıdır. Üçüncüsü gerçekten kullanılabilir bir fiyatın ne zaman ortaya çıktığıdır. Bir kaynak veriyi gecikmeli yayımlıyorsa veya ilk yayından sonra sayıları revize ediyorsa o anda mevcut olan sürümle sonradan gördüğümüz sürümü de ayırmalıyız.

**Kurgusal örnek:** A piyasası 09:00'da yükselmeye başlıyor. Haber 09:04'te yayımlanıyor. B piyasasında kullanılabilir ilk fiyat 09:10'da oluşuyor. O zamana kadar B, 100'den 108'e çıkmış durumda; 09:30'da 109 oluyor. Haber sonrası alınan bir kararı test ediyorsak 100'den 108'e hareket bizim sonucumuz değildir. Kullanılabilir girişten itibaren fiyat yalnızca 1 birim, yani maliyetlerden önce yaklaşık %0,93 artmıştır. Gerçekten alabileceğimiz satış teklifi daha da yüksekse geriye daha az hareket kalır.

Bu, A'daki hareketi ilgisiz kılmaz. Farklı kuralı, daha hızlı kaynağı veya başka bir enstrümanı olan biri için yararlı olabilir. Sadece, daha eski ve daha iyi bir giriş fiyatını ödünç alıp sonucunu sonraki karara yazamayacağımız anlamına gelir.

Mum grafiğinin de ayrı bir tuzağı var. Bir mumun en yüksek ve en düşük değerini bilmek, hangisinin önce geldiğini mutlaka göstermez. Her iki seviyeye dokunulması zıt sonuçlar doğurabilirdi ise gerekçesiz biçimde işimize geleni seçemeyiz. Daha ayrıntılı veri bunu çözebilir. O veri yoksa dürüst sonuç bir aralık vermek veya pozisyonu çözümlenemedi olarak işaretlemektir.

**Alıştırma:** B'de son işlem 108'den gerçekleşti, ancak alım yapabileceğiniz ilk satış kotasyonu 108,50 idi. 09:30'da 109'dan değil, 108,70'ten çıkabiliyorsunuz. Ne kalır? Komisyon öncesi birim başına 1,00 değil, sadece 0,20. Gidiş-dönüş komisyonu birim başına 0,25 ise pozisyon zarar eder. Grafik okumakla gerçekleştirilebilir bir sonucu modellemek arasındaki fark budur.

Hava koşulları da başka bir örnek. Elektrik ihalesinden önceki bir kararı değerlendirmek için o sırada bilinen tahminle daha sonraki fiyatı karşılaştırın. Sonradan ölçülen üretimi veya ertesi gün yayımlanan daha iyi bir tahmini onun yerine koymayın. Gerçekte ne olduğunu gösteren veriler sonucu açıklamaya yardımcı olabilir. Geriye taşınıp önceden bilinen veriymiş gibi sunulamaz.

<a name="chapter-04"></a>

## 4. Bir piyasa diğerine öncülük eder mi?

![Görsel 4: Bir piyasa diğerine öncülük eder mi?](figure-04-lead-lag.svg)

*① Ortak neden. ② A, B'yi önceliyor: sınanması gereken ayrı bir varsayım.*

Benzer yön, A piyasasının B'yi sürüklediğini kanıtlamaz. Beklentiler, risk iştahı veya iki piyasayı da etkileyen bir haber yüzünden iki fiyat birlikte yükselebilir. Ayrıca sadece belirli bir dönemde birlikte hareket edebilirler. Likidite değiştiğinde veya başka bir bilgi önem kazandığında ilişki tersine dönebilir.

Bu rehberde **öncülük**, pratik bir soruya işaret eder: A'yı gözlemledikten sonra, B'de henüz meydana gelmemiş ve gerçekçi bir fiyattan hâlâ erişilebilir bir hareket belirlenebilir mi? A piyasasındaki daha erken zaman damgası yetmez. Piyasalardan biri hafta sonu işlem görür, diğeri pazartesi açılırsa, görülen öncülük yalnızca işlem takvimindeki fark olabilir.

Yön ile orantı da farklıdır. “A %1, B %2 arttı” ifadesi ikiye bir ilişki bulunduğunu göstermez. Bunun daha küçük ve büyük hareketlerde, düşüşlerde, sakin seanslarda ve farklı haber türlerinde yeniden görülüp görülmediğine bakmamız gerekir. Bir ilişki yalnızca belirli bir tür durumda ortaya çıkıyorsa yine ilginç olabilir. Ama buna evrensel kural diyemeyiz.

Sadece B'den ne çıkarılabileceği yararlı bir kıyastır. Her iki sürüm benzer performans gösteriyorsa ek bilgi etkileyici gelebilir, ama uygulamada bir şey katmıyor olabilir. Gecikmeler ve maliyetler hesaba katıldığında fark ortadan kalkıyorsa bilginin işlemler için faydalı olup olmadığı sorusu yanıtlanmış olur.

**Alıştırma:** A'nın önce hareket ettiği altı olayınız var. Dördünde B kapalıyken iki piyasa da aynı haberi aldı. Diğer ikisinde B zaten açıktı. Öncülüğü araştırmak için hangileri daha iyi başlangıçtır? Piyasanın açık olduğu iki olay, fakat iki örnek güçlü bir iddia için yetersiz. Diğer dört durumdan işlem takvimlerinin farklılığını öğrenebiliriz. Onları atmak değil, doğru etiketlemek gerekir.

Araştırma yöntemi kriptodan dövize ve enerjiye taşınabilir: saati izle, basit bir alternatifle karşılaştır, maliyetleri hesaba kat ve fikre ters düşen örnek ara. Somut kuralların yöntemle birlikte taşınacağını varsaymıyoruz. Bir piyasada avantaj bulunması, aynı kararı her yerde uygulama gerekçesi değildir.

<a name="chapter-05"></a>

## 5. Maliyetlerden sonra ne kalır?

![Görsel 5: Maliyetlerden sonra ne kalır?](figure-05-after-costs.svg)

*Grafikteki hareket → işlem yapılabilir fiyat farkı → ücretler sonrası sonuç. Kurgusal veriler.*

Grafikte en çok fiyat hareketi göze çarpar. Ancak sonuç alış ve satış kotasyonları arasındaki farka, komisyonlara ve emir büyüklüğüne de bağlıdır. **Makas**, en iyi alış ile en iyi satış kotasyonu arasındaki farktır. **Fiyat kayması**, beklenen işlem fiyatı ile ilgili koşullarda kullanılabilen veya elde edilen fiyat arasındaki farktır. **Likidite** yalnızca işlem yapan birilerinin bulunması değildir; fiyatı önemli ölçüde değiştirmeden ne kadar alım veya satım yapılabileceğiyle de ilgilidir.

**PLN cinsinden kurgusal örnek:** Grafik 100'den alıp 102'den satmayı düşündürüyor. Uygulanabilir kotasyonlar 100,60'tan alıp 101,40'tan satabileceğinizi gösteriyor. İki zloti 80 groşa düşüyor. Toplam komisyon 90 groşsa yükselen grafiğe rağmen sonuç **−0,10 PLN**. Grafik fiyatları ile kullanılabilir kotasyonlar arasındaki fark zaten modellenen yürütme fiyatlarına yansımıştır. Ayrı bir masraf gibi yeniden düşmeyiz.

| Neyi ölçüyoruz? | Kurgusal değer | Sayı neyi anlatır? |
|---|---:|---|
| Grafik fiyatları arasındaki fark | +2,00 PLN | Referans hareketi; işlem sonucu değil |
| Gerçekleştirilebilir satış ile alış arasındaki fark | +0,80 PLN | Komisyon öncesi sonuç |
| Toplam komisyon | −0,90 PLN | İşlemin her iki ayağının maliyeti |
| Komisyon sonrası sonuç | **−0,10 PLN** | Hesap kapandığında modelde kalan |

Basit örneğe sığmayan maliyetler de vardır. Finansman gerektiren bir enstrümanın maliyeti elde tutma süresine bağlı olabilir. Vade ayı değiştirilirken piyasa hareketini sözleşme değişiminin etkisinden ayırın. Sonuçları PLN cinsinden hesaplıyor, başka para biriminde işlem yapıyorsak pozisyonun kendi getirisi PLN cinsinden değerindeki değişimden farklı olabilir. Bir bileşen teste uygulanıyorsa ayrı bir satırda yer almalıdır.

Aynı ölçeği karşılaştırmak önemlidir. Tek bir işlem kâr etti diye portföyün tamamındaki zarar kapanmaz. Sabit komisyon büyük alımda düşük, küçük bir alımda önemli olabilir. Daha büyük bir emir ise daha kötü fiyattan gerçekleşebilir. “Büyük pozisyon aynı oranda kazandırır” ve “daha çok işlem orantılı olarak daha fazla kâr demektir” birer varsayımdır, bulgu değil.

Model komisyonları en küçük para birimine kadar indirebilir. Ama asıl belirsizlik, seçilen büyüklüğün önerilen giriş fiyatından gerçekleştirilip gerçekleştirilemeyeceği olabilir. Sadece son işlem fiyatı biliniyorsa daha kötü gerçekleşmenin sonucu nasıl değiştireceğini göstermeli ya da verinin soruyu yanıtlayamadığını söylemeliyiz. Fazladan ondalık basamak, varsayılan giriş fiyatını daha güvenilir yapmaz.

**Alıştırma:** Bir strateji sekiz defa 1 PLN kazanıp iki defa 5 PLN kaybediyor. %80 başarı kâr anlamına mı gelir? Hayır. 8 PLN kazançtan 10 PLN kayıp çıkarılınca, komisyonlardan önce sonuç **−2 PLN** olur. Raporun kazanma oranı yanında kazanç ve kayıp büyüklüğünü ve süreçteki düşüşlerin boyutunu da vermesi gerekir.

<a name="chapter-06"></a>

## 6. Piyasa dışında kalmak ne zaman mantıklı?

![Görsel 6: Piyasa dışında kalmak ne zaman mantıklı?](figure-06-no-trade.svg)

*Görsel 6. Piyasa dışında kalmak ne zaman mantıklı?.*

Pozisyonda olmamak bir sonuçtur, fakat bunların hepsi aynı anlama gelmez. Sistemin geçerli verisi olduğu hâlde veriler girişi desteklemiyorsa piyasa dışında kalmayı seçmiştir. Güncel fiyat yoksa veri eksiktir. Piyasa desteklenmiyor veya teknik kontrol başarısız olduysa sistem engellenmiştir. Portföyde bu durumlar bir süre aynı görünebilir. Öğrettikleri bakımından farklıdırlar.

| Ne oldu? | “İşlem yok” ne anlama geliyor? |
|---|---|
| Bilgi vardı ama girişi gerekçelendirmedi | Bilinçli olarak piyasa dışında kalma |
| Güncel fiyat veya önemli bir girdi eksikti | Fırsat değerlendirilmedi; veri yetersiz |
| Enstrüman desteklenmiyordu veya bir kontrol başarısız oldu | Teknik engel; piyasa sinyali değil |
| Giriş denendi ama uygun fiyattan gerçekleşmedi | İşlem gerçekleşmedi; kurgusal işlem saymıyoruz |

Girişleri atlama kuralını değerlendirirken yalnızca engellenen zararlara bakmıyoruz. Kaçırılan kazançları da sayıyoruz. Kural 8 PLN'lik bir zararı önlerken 4'er PLN'lik üç kazancı atlattıysa bu basit örnekte sonucu 4 PLN geriye götürmüştür. Bu, kuralın mutlaka değersiz olduğu anlamına gelmez. Alışılmadık derecede zor koşullarda riski azaltmış olabilir. O etkiyi getiri iyileşmesi gibi değil, olduğu gibi anlatmak gerekir.

Üç ayrı karşılaştırma yararlıdır: nakitte kalmak, ek filtre olmadan aynı düzeni kullanmak, aynı piyasada basit bir referans kullanmak. Nakit, harekete geçmenin bir şey katıp katmadığını söyler. Filtresiz sürüm filtrenin süreci iyileştirip iyileştirmediğine bakmaya yarar. Basit referans ise karmaşıklığın doğrudan bir alternatife kıyasla katkısını gösterir. Tüm karşılaştırmalar eşleşen zaman aralıkları, karşılaştırılabilir risk ve tutarlı maliyet hesabı ister.

Pozisyon açıldıktan sonra soru değişir. Girişte fırsatın gerekçeli olup olmadığını sorarız. Sonra ilk gerekçenin hâlâ geçerli olup olmadığına bakarız. Bu bir araştırma yönüdür, özelliğin uygulandığı iddiası değil. Özellikle “toparlanır” düşüncesi sırf pozisyonun şimdiye kadar kaybettiği miktardan çıkarılmamalıdır. Açık pozisyonların nasıl yönetildiğini incelemek için o anda mevcut yeni bilgilere ve sistemin kararıyla testin planlı bitişi arasında açık bir ayrıma ihtiyacımız var.

<a name="chapter-07"></a>

## 7. İlginç bir sonuçla kanıtı nasıl ayırıyoruz?

![Görsel 7: İlginç bir sonuçla kanıtı nasıl ayırıyoruz?](figure-07-evidence.svg)

*Görsel 7. İlginç bir sonuçla kanıtı nasıl ayırıyoruz?.*

Önce yanlışlanabilecek bir soru kuruyoruz. “A piyasası bazen yardımcı olur” ifadesinin sınırı belirsizdir. “Karşılaştırılabilir olaylarda A'dan bilgi eklemek, A'yı kullanmayan aynı yaklaşıma kıyasla maliyet sonrası sonuçları iyileştirir” ifadesi ise başarısız olabilecek bir test sunar. Yine de karşılaştırılabilir olay ve iyileşmenin ne anlama geldiği önceden tanımlanmalıdır. Bu herkese açık notlarda ilkeyi anlatıyor, özel kıstasları yayımlamıyoruz.

Sonra fikrin geliştirildiği dönemle değerlendirildiği dönemi ayırın. Bir sonucu görüp kuralı değiştirdiğimizde o veri parçası artık yeni değildir. Öğrenmemize yardım edebilir, ama bağımsız test olmaz. Birçok sürümü deneyip yalnızca kazananı anlatırsak sorun büyür. [Bailey ve yazar arkadaşları](https://escholarship.org/uc/item/4w1110bb), geçmiş veri testlerinde aşırı uyumu ele alıyor.

Bağımsızlık da önemlidir. Aynı haber etrafında art arda görülen beş hareket, beş bağımsız kanıt olmayabilir. Tek manşete tepki veren on varlık o olay hakkında çok, aynı ilişkinin gelecek ay tekrar görülmesi hakkında pek az şey söyleyebilir. Raporu uzatmak bunu çözmez. Farklı olaylar, başka dönemler ve yapabileceğimiz çıkarımlar konusunda net sınırlar gerekir.

Varsayımlar değişince sonucun nasıl değiştiğini de denetliyoruz. Sonuç daha kötü bir gerçekleşmeye dayanıyor mu? Tek istisnai güne mi bağlı? Test boyunca zaten yükselen bir piyasadan mı geliyor? Birkaç kötü olay çok sayıda küçük kazancı siliyor mu? Duyarlılık analizi fikrin ne zaman çalışmaz hâle geldiğini aramalıdır. En güzel tabloyu hazırlama yarışması değildir.

Olumsuz veya belirsiz bir sonuç farklı dürüst raporlara yol açabilir. “Bu sürüm, bu örneklemde maliyetlerden sonra kaybetti” ifadesi, “yeterince verimiz yok”tan daha belirgindir. İkisi de “test teknik nedenlerle çalıştırılamadı”dan farklıdır. Hiçbiri kendiliğinden fikrin imkânsız olduğunu veya birkaç düzeltmeyle kesin çalışacağını kanıtlamaz. Kanıtın neyi yanıtladığını ve neyi yanıtlamadığını kaydediyoruz.

### Bizi daha az ve daha çok ne ikna eder?

Tek kârlı işlem, iyi bir haftanın ekran görüntüsü, kâr ve zarar büyüklükleri belirtilmeden verilen yüksek başarı oranı veya kuralın kurulduğu veri üzerindeki güçlü sonuç bizi pek ikna etmez. Daha ikna edici kanıt, neyin neyle karşılaştırılacağını önceden belirtir, başarısız vakaları içerir ve gerçekçi masraflar çıktıktan sonra yeni veride de geçerliliğini korur. O durumda bile koşullar değişebilir.

<a name="chapter-08"></a>

## 8. Herkese açık üç örnek olay

![Görsel 8: Herkese açık üç örnek olay](figure-08-cases.svg)

*Görsel 8. Herkese açık üç örnek olay. Kurgusal örnek.*

Aşağıdaki bütün rakamlar kurgudur. NUMFECT'in özel günlüğünden alıntı, strateji ayarı veya emir zamanı hakkında talimat değildir.

### A. Hafta sonu kripto, pazartesi petrol

Cumartesi önemli bir bilgi yayımlanıyor. Kripto piyasası açık ve düşüyor. Petrol pazartesi, cuma kapanışından daha yüksek açılıyor. Bunları aynı grafiğe koyunca kriptonun petrolü “önceden haber verdiğini” söylemek kolaydır. Ancak her iki hareket de aynı haberden kaynaklanmış olabilir. Kriptoyu önce tepki verirken gördük, çünkü o işlem görüyordu; bu örnekteki petrol fiyatları ise hafta sonu mevcut değildi.

**Sınanacak soru:** Pazartesi açılışından sonra, hafta sonundaki kripto hareketi kamuya açık bilgilerin ve açılış farkının ötesinde bir şey ekliyor mu? Petrol hareketinin çoğu cuma ile pazartesi arasında gerçekleştiyse bunu pazartesi açılan işleme yazmayın. İlk gerçekleştirilebilir fiyat sonrasında kalan kısmı karşılaştırın.

**Ne yanlışlayabilir?** Ortak bilgi ve işlem maliyeti hesaba katıldığında kripto gözlemi sonucu iyileştirmiyorsa avantajı desteklemiyordur. Grafik yine çarpıcı görünebilir. [EIA Brent spot serisi](https://www.eia.gov/dnav/pet/hist/rbrteD.htm) gibi günlük veriler bağlam için yararlıdır; belirli bir enstrümanın hangi fiyattan gerçekleştirileceğini belirlemezler.

### B. Rüzgâr zayıfken cumartesi daha ucuz elektrik

Cuma teslimi ortalama elektrik fiyatının 400 PLN/MWh ve cumartesi tesliminin 240 PLN/MWh olduğunu düşünün. Biri mutlaka rüzgârın geri döndüğünü varsayıyor. Oysa bu örnekte rüzgâr tahmini zayıf kalırken hafta sonu talep beklentisi düşüyor. Başkası komşu bölgede de fiyatların aşağıda olduğunu görüp tek sebebin bu olduğunu öne sürüyor. Haklı olabilir, ancak iki ortalamadan bunu bilemeyiz.

**Sınanacak soru:** Rüzgâr ve güneş tahminleri benzerken talep beklentisindeki değişim fiyat hareketini açıklamaya yardım ediyor mu? İhale öncesinde mevcut öngörüleri, çevre piyasalar hakkındaki bilgiyi ve teslimat gününün gerçekleşen verilerini ayırın. Farklı bölgelerin fiyatlarını da ayırın: piyasaların bağlantılı olması ürünlerin aynı olduğu veya tüm hareketlerin tek sebebi olduğu anlamına gelmez.

**Ne yanlışlayabilir?** Başka değişkenler dâhil edildiğinde hafta sonu etkisi kaybolabilir veya benzer tahminleri daha sonraki seanslarda farklı sonuçlar izleyebilir. Tek bir ikna edici cumartesi bir kural oluşturmaz. Elektriği yalnızca gözlemlesek ve hiç sanal elektrik işlemi yapmasak da bu çalışma işe yarayabilir.

### C. Zararları önleyen ve kazançları da ortadan kaldıran filtre

Yirmi kurgusal fırsatı sınadığınızı düşünün. Ek bir kural olmadan maliyet sonrası sonuç +12 PLN. Bir filtre devreye girince içlerinde zarar edenler de bulunan sekiz pozisyon atlanıyor. Önlenen zararların toplamı 9 PLN, kaçırılan kazançların toplamı ise 14 PLN. Filtreli sürüm +7 PLN ile kapanıyor. “Filtre çeşitli zararları önledi” demek doğru olabilir; fakat resmin diğer yarısını dışarıda bırakarak okuyucuyu yine de yanıltabiliriz.

**Sınanacak soru:** Filtre gerçekten iyileştirmek istediğimiz şeyi iyileştiriyor mu? Amaç kârsa bu örnekte hayır. Amaç zirveden en büyük düşüşü azaltmaksa kapanış sonucu bunu söylemez. Portföyün değerinin süreçte nasıl değiştiğini görüp riski karşılaştırmamız gerekir.

**Ne yanlışlayabilir?** Filtre benzer koşullarda aynı sayıda pozisyonu atlamaktan daha iyi sonuç vermezse veya testi başka dönemde yinelediğimizde etki kaybolursa, belirli seçim kuralının daha az işlem yapmaktan öte bir katkı sağladığını gösteren kanıt yoktur.

### Üç olay için ortak bir soru

Her olay için iki cümle yazın: “Karardan önce ne biliyordum?” ve “Neyi ancak sonrasında öğrendim?” İkinci cümle, sistemin daha önce bildiğini iddia ettiğiniz şeyi değiştiriyorsa testi düzeltmek gerekir. Ardından, hiç harekete geçmeseydiniz veya daha basit bir karar verseydiniz sonucun ne olacağını sorun. Bu üç soru, çalışmayı tek başına son getiri oranından daha iyi anlatır.

<a name="chapter-09"></a>

## 9. Raporlarımızda neler göreceksiniz?

![Görsel 9: Raporlarımızda neler göreceksiniz?](figure-09-report.svg)

*Görsel 9. Raporlarımızda neler göreceksiniz?.*

Herkese açık bir not, kod okunmadan anlaşılabilmeli ve beş soruya yanıt vermelidir:

1. **Neyi sınadık?** Bir işlem avantajı hakkında genel vaat değil, belirli bir soru.
2. **Neyi kullandık?** Simülasyon verisi, geçmiş veriler veya kamuya açık gözlemler; gerekiyorsa dönem ve işlem maliyeti sınıfları.
3. **Neyle karşılaştırdık?** Nakit, daha basit sürüm veya başka bir uygun kıyas.
4. **Ne oldu, nerede başarısız oldu?** Olumsuz ve sonuçsuz durumlar da buna dâhil.
5. **Bu neyi kanıtlamaz?** Teknik yürütme, araştırma bulgusu ve gerçek piyasada kârlılık ayrı ayrı iddialardır.

Herkese açık bir not şöyle diyebilir: “Ek bir bilgi kaynağının geçmişten yeniden oynatılan bir kararı iyileştirip iyileştirmediğini sınadık. Bilginin kullanılabilmesi için gereken gecikme hesaba katılınca etki, maliyetler sonrası kalıcı olmadı. Sonuç bu örneklem için geçerli olup diğer dönemleri açıklığa kavuşturmuyor.” “Bir avantaj bulduk” kadar çarpıcı olmayabilir, ama okuyucuya durumun ne olduğunu söyler.

Kimsenin ölçmediği bir sonuçtan manşet rakamı çıkarmayacağız. Yapay fiyatlarda kâr eden bir dakikalık test yine tek testtir. Sonucu bir gündeki dakika sayısıyla çarpmak, bütün gün ne olduğunu değil, bir aritmetik sorusunu yanıtlar. İşlem yapılabilir fırsatlar, maliyetler ve zararlar için ayrı ölçüm gerekir. Varsayımsal sayıları pazarlama vaadine çevirmeyiz.

Yayının sınırı basittir: soruları, kanıtı nasıl değerlendirdiğimizi ve paylaşılması uygun olanı dikkatli bir dille açıklarız. Kaynak kodu, özel dosyaları, karar eşikleri ve ayarlarını, portföy yapılandırmalarını, yürütme kayıtlarını, erişim bilgilerini veya projenin özel altyapısına ait bağlantıları paylaşmayız. Okuyucular motoru yeniden kurma talimatları olmadan da neyi sınadığımızı anlayabilir.

Bu aşamada gelecekteki kullanıcı açısından başlıca fayda, gerçek işlem hesabı açmadan bir kararı inceleyebilmek. Proje açısından da fayda somut: zayıf fikirleri daha hızlı bırakıp gerçekten bir şeyi açıklayan deneylere daha çok zaman ayırabiliriz. Haftanın en önemli sonucu “henüz bilmiyoruz” olsa bile bu ilerlemedir.

<a name="chapter-10"></a>

## 10. Terimler ve kaynaklar

![Görsel 10: Terimler ve kaynaklar](figure-10-glossary.svg)

*Görsel 10. Terimler ve kaynaklar.*

| Terim | Basit anlatımı |
|---|---|
| Sanal işlem | Gerçek emir ve para olmadan sanal sermayeyle simülasyon |
| Kotasyon | Kullanılabilir alış veya satış fiyatı; her zaman son işlem fiyatı değildir |
| Makas | Alış ve satış kotasyonu arasındaki fark |
| Fiyat kayması | Beklenen ve elde edilen işlem fiyatları arasındaki fark |
| Kıyas ölçütü | Sonucu değerlendirmek için kullanılan alternatif, örneğin nakit tutmak |
| Zirveden düşüş | Portföy değerinin önceki zirvesine kıyasla ne kadar gerilediği |
| Öncülük | Bir piyasadaki gözlemin başka piyasadaki sonraki hareketi değerlendirmeye yardımcı olması |
| Bağımsız test | Kuralı seçmekte kullanılmamış veriyle yapılan değerlendirme |
| Referans fiyat | Gözlem veya değerleme için kullanılan, yürütmede mevcut olması gerekmeyen fiyat |

**Ek okumalar:** [ENTSO-E: Avrupa gün öncesi piyasası](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/), [EIA: günlük Brent spot fiyatları](https://www.eia.gov/dnav/pet/hist/rbrteD.htm), [Polonya Merkez Bankası: döviz kuru yayımlama takvimi](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/) ve [Bailey ve arkadaşları: geriye dönük testte aşırı uyum](https://escholarship.org/uc/item/4w1110bb). Bunlar eğitim amaçlı kaynaklardır, özel veri sağlayıcılarının veya etkin entegrasyonların listesi değildir.

İyi bir sistem hem “neden?” hem de “neyi bilmiyorum?” sorusuna cevap verebilmeli. NUMFECT'i iki cevabın da sonucun yanında görünmesi için geliştiriyoruz.

[X'te NUMFECT](https://x.com/NUMFECT)

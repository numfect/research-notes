# NUMFECT | Apa yang sudah tercermin dalam harga pasar?

[English](README.md) · [Polski](README.pl.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · **Bahasa Indonesia** · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**Tidak mengambil posisi juga merupakan sebuah posisi.**

NUMFECT adalah prototipe untuk menguji keputusan tanpa mempertaruhkan uang sungguhan. Panduan publik ini menjelaskan apa yang kami amati di pasar kripto, valuta asing, dan pasar yang kurang banyak diikuti; apa yang kami anggap sebagai bukti; serta mengapa mengambil posisi perlu dibandingkan dengan tidak mengambil posisi. Semua contoh angka di bawah ini bersifat fiktif. Panduan ini tidak berisi kode sumber, aturan eksekusi, maupun hasil pengujian privat.

**Waktu baca: sekitar 30 menit, termasuk contoh dan latihan singkat.**

### Daftar isi

1. [Apa yang kami bangun dan sudah sampai di mana](#chapter-01)
2. [Apa yang kami amati](#chapter-02)
3. [Apa yang diketahui ketika keputusan dibuat](#chapter-03)
4. [Apakah satu pasar mendahului pasar lain?](#chapter-04)
5. [Apa yang tersisa setelah biaya?](#chapter-05)
6. [Kapan tidak mengambil posisi masuk akal](#chapter-06)
7. [Bagaimana kami membedakan hasil menarik dari bukti?](#chapter-07)
8. [Tiga studi kasus publik](#chapter-08)
9. [Apa yang akan Anda lihat dalam laporan](#chapter-09)
10. [Glosarium dan sumber](#chapter-10)

<a name="chapter-01"></a>

## 1. Apa yang kami bangun dan sudah sampai di mana

![Ilustrasi 1: Apa yang kami bangun dan sudah sampai di mana](figure-01-prototype.svg)

*Ilustrasi 1. Apa yang kami bangun dan sudah sampai di mana.*

Bayangkan Anda membuka grafik pada malam hari. Anda bisa melihat kapan harga jatuh, kapan harga memantul, dan kapan Anda “tinggal beli saja”. Itu gambaran yang benar tentang grafik, tetapi bukan gambaran yang benar tentang keputusan. Pada pagi hari, Anda belum tahu apa yang akan terjadi berikutnya. Saat Anda melihat perubahannya, pasar mungkin sudah memasukkan sebagian besar informasi ke dalam harga. Harga di layar bisa tampak lebih baik daripada harga yang benar-benar bisa Anda peroleh saat membeli. Dan jika Anda sudah masuk, Anda belum tentu tahu apakah sebaiknya menunggu atau keluar.

NUMFECT dirancang untuk membawa kita kembali ke momen tersebut. Kami ingin melihat informasi apa yang saat itu tersedia, keputusan apa yang didukung oleh informasi tersebut, apa yang bisa menghalangi eksekusi, dan berapa yang tersisa setelah biaya. Pengguna harus bisa membedakan antara “sistem melihat peluang”, “simulator membuka posisi”, dan “posisi itu menghasilkan keuntungan”. Ketiganya mudah tercampur.

Untuk saat ini, kami mulai dari kripto dalam mode **perdagangan simulasi (paper trading)**, yaitu menggunakan uang virtual. Prototipe sudah menyelesaikan satu siklus terkendali: membeli, menjual, dan membukukan biaya. Dalam pengujian lain, versi tersebut tidak membuka posisi pada pasar yang belum didukung. Keduanya adalah capaian teknis yang berbeda: pencatatan transaksi yang benar dan penolakan transaksi yang benar. Tidak satu pun membuktikan strategi itu menguntungkan. Panduan ini bukan layanan perdagangan langsung, tidak menerbitkan sinyal, dan tidak menjanjikan imbal hasil.

Produk yang pada akhirnya kami bangun harus tetap berguna ketika strategi gagal. Jika jawabannya “grafiknya tampak bagus, tetapi aturannya merugi setelah biaya”, pengujian tetap berhasil menjalankan fungsinya. Kami dapat meninggalkan gagasan itu tanpa kehilangan uang sungguhan. Karena itulah kami tidak ingin mengukur kemajuan hanya dari jumlah indikator, otomatisasi, atau transaksi baru.

Kami membedakan tiga hal: **observasi** menjelaskan apa yang terjadi; **pengujian** memeriksa sebuah penjelasan; dan **kesimpulan** menjelaskan apa yang betul-betul dijawab oleh pengujian. Cerita yang meyakinkan bukan pengganti pengujian, dan pengujian yang berhasil secara teknis tidak sama dengan keunggulan perdagangan. Catatan ini membahas pertanyaan dan standar pembuktian. Logika eksekusi, parameter, dan bahan penelitian internal tetap privat.

<a name="chapter-02"></a>

## 2. Apa yang kami amati

![Ilustrasi 2: Apa yang kami amati](figure-02-markets.svg)

*Ilustrasi 2. Apa yang kami amati.*

| Bidang | Apa yang ingin kami pahami | Posisi kami saat ini |
|---|---|---|
| Kripto | Bagaimana pergerakan berlangsung, perbedaan likuiditas, dan berapa banyak pergerakan yang tersisa setelah reaksi awal | Fokus awal prototipe perdagangan simulasi |
| Valuta asing (FX) | Bagaimana sesi, informasi bersama, dan mata uang pelaporan memengaruhi perbandingan | Arah penelitian mendatang |
| Energi | Bagaimana cuaca, permintaan, dan kendala pasokan memengaruhi harga listrik, gas alam, dan minyak | Observasi dan pertanyaan untuk pengujian |
| Emisi, logam, angkutan, dan air | Apa yang diukur berbagai seri dan kapan seri itu membantu menjelaskan pasar lain | Observasi; angka yang dilaporkan belum tentu harga yang dapat ditransaksikan |

### Kripto: grafik yang mirip tidak berarti pasarnya sama

Ketika aset kripto besar bergerak, banyak aset lain bisa bereaksi hampir bersamaan. Kami tidak sedang menghitung berapa banyak garis yang tampak serupa. Kami ingin memisahkan pergerakan bersama dari situasi ketika satu pasar benar-benar mendahului pasar lain. Aset kecil bisa menunjukkan persentase perubahan yang lebih besar sambil memiliki likuiditas yang lebih rendah. Jika satu transaksi kecil mengubah harga terakhir, grafik mungkin memberi kesan ada peluang yang tidak bisa diperoleh oleh pesanan yang lebih besar.

Kami juga memperhatikan **mata uang yang digunakan untuk mengukur hasil**. Sebuah aset bisa naik dalam zloty Polandia, tetapi turun terhadap aset yang dipakai untuk membelinya. Jika pertanyaannya “berapa nilai posisi saya sekarang dalam PLN?”, penilaian dalam zloty penting. Jika pertanyaannya “apakah pertukaran ini memberi saya lebih banyak unit mata uang awal?”, pasangan perdaganganlah yang penting. Jawabannya dapat berbeda dan keduanya tetap benar.

### Valuta asing: pergerakan mata uang atau perubahan kondisi?

Dua pasangan bisa bereaksi serupa karena salah satu mata uangnya sama atau karena kedua pasar menerima berita makroekonomi yang sama. Kami ingin membedakan itu dari keadaan ketika pengamatan terhadap pasar pertama membantu memperkirakan pergerakan yang kemudian terjadi di pasar kedua. Untuk itu, periode waktunya harus sepadan, titik awalnya jelas, dan informasi yang sudah diketahui perlu diperiksa.

Kurs acuan berguna untuk menilai portofolio, tetapi tidak sama dengan penawaran beli atau jual pada saat keputusan dibuat. Entri pagi hari tidak boleh dinilai dengan kurs yang baru diumumkan kemudian seolah-olah sistem sudah mengetahuinya. Laporan kami perlu membedakan kurs untuk pembukuan dari data pasar untuk memutar ulang suatu keputusan. Bank Nasional Polandia menjelaskan [jadwal publikasi kursnya](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/).

### Energi: kondisi fisik tercermin dalam harga

Harga listrik untuk satu hari penyerahan dapat dipengaruhi permintaan yang diperkirakan, kapasitas produksi yang tersedia, cuaca, dan kemampuan jaringan transmisi. Ini bukan sekadar satu batang grafik lagi untuk disandingkan dengan grafik kripto. Dalam data pasar sehari ke depan, kami memisahkan hari penyerahan dari waktu pengumuman hasil lelang. “Apa yang bisa diketahui sistem sebelum lelang?” bukan pertanyaan yang sama dengan “cuaca apa yang benar-benar terjadi?” [ENTSO-E](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/) menjelaskan lebih lanjut penyatuan pasar sehari ke depan di Eropa.

Untuk minyak dan gas alam, kami membedakan kejutan berita dari gangguan pasokan yang telah dikonfirmasi. Salah satu hipotesisnya adalah pergerakan lebih mungkin berlanjut jika masalah fisik masih berlangsung. Namun, itu mungkin tidak membantu: ketika gangguannya resmi dikonfirmasi, perkiraan tentang besarnya gangguan bisa saja sudah tercermin dalam harga. Keduanya dapat benar sekaligus. Kami membandingkan kejadian serupa untuk mengetahui apakah setelah konfirmasi biasanya masih ada pergerakan yang tersisa.

### Pasar yang kurang diikuti: indeks memberi informasi, bukan memasang pesanan

Indeks angkutan bisa menjelaskan biaya pengiriman pada segmen tertentu. Itu bukan harga tunggal untuk semua muatan dan rute. Indeks air menggambarkan bagian tertentu dari pasar, bukan harga air yang berlaku universal. Kontrak komoditas, indeks, dan produk yang diperdagangkan di bursa untuk memperoleh eksposur pada komoditas yang sama dapat memiliki harga serta perilaku yang berbeda. Perbedaan tidak otomatis berarti data buruk. Cari tahu dulu apa yang diukur oleh setiap seri.

Jika satu seri mengikuti sesi bursa dan seri lain diperbarui setiap minggu, menyalin pengamatan terakhir ke hari kosong tidak menghasilkan data baru. Saat bulan kontrak berganti, pastikan apakah perbandingannya menggunakan kontrak yang sama atau rangkaian beberapa kontrak yang digabungkan dengan aturan yang jelas. Seri-seri ini bisa membantu kami menyusun pertanyaan yang lebih baik. Namun, seri tersebut tidak dapat membuktikan keuntungan dari posisi yang tidak pernah diputar ulang.

### Cara membaca peta ini

Ini peta minat penelitian, bukan katalog fitur yang telah selesai. Tertarik pada sebuah pasar bukan berarti kami memiliki data yang cukup baik, bisa memasang pesanan, atau telah menemukan keunggulan. Ketiganya diperiksa secara terpisah. Kadang sebuah pasar menarik justru karena membantu menjelaskan pergerakan di tempat lain, meskipun tidak pernah menjadi objek perdagangan dalam simulasi.

<a name="chapter-03"></a>

## 3. Apa yang diketahui ketika keputusan dibuat

![Ilustrasi 3: Apa yang diketahui ketika keputusan dibuat](figure-03-clock.svg)

*09:10 adalah waktu masuk fiktif. Kenaikan ke 108 terjadi sebelumnya.*

Satu grafik bisa menyembunyikan beberapa waktu yang berbeda. Pertama, waktu kejadian. Kedua, waktu informasi tersedia untuk publik. Ketiga, waktu penawaran yang benar-benar bisa digunakan tersedia. Jika sumber data terlambat atau merevisi angka setelah publikasi pertama, kami juga perlu membedakan versi yang tersedia saat itu dari versi yang baru terlihat belakangan.

**Contoh fiktif:** Pasar A mulai naik pada pukul 09.00. Berita muncul untuk publik pukul 09.04. Penawaran pertama di pasar B yang bisa digunakan baru muncul pukul 09.10. Saat itu B sudah naik dari 100 ke 108, lalu mencapai 109 pukul 09.30. Jika kami menguji keputusan yang dibuat setelah berita, pergerakan dari 100 ke 108 bukan hasil kami. Dari titik masuk yang tersedia, harga hanya naik 1, atau sekitar 0,93% sebelum biaya. Jika harga jual yang tersedia bagi pembeli masih lebih tinggi, bagian pergerakan yang tersisa menjadi lebih kecil.

Ini bukan berarti pergerakan di A tidak relevan. Informasi itu mungkin berguna bagi orang dengan aturan lain, sumber yang lebih cepat, atau instrumen yang berbeda. Artinya, kita tidak bisa mengambil harga masuk yang lebih baik dari masa lalu lalu menganggap hasilnya berasal dari keputusan yang baru dibuat belakangan.

Batang kandil juga punya jebakan sendiri. Mengetahui harga tertinggi dan terendah satu batang belum tentu memberi tahu mana yang terjadi lebih dahulu. Jika kedua tingkat itu dapat memicu hasil yang berlawanan, kami tidak boleh begitu saja memilih urutan yang menguntungkan. Data yang lebih rinci dapat menjawabnya. Jika data itu tidak ada, pilihan jujur adalah melaporkan kisaran hasil atau menandai posisi sebagai belum dapat dipastikan.

**Latihan:** Harga transaksi terakhir B adalah 108, tetapi penawaran pertama yang bisa Anda beli berada di 108,50. Pada pukul 09.30, Anda bisa keluar di 108,70, bukan 109. Apa yang tersisa? Hanya 0,20 per unit sebelum biaya, bukan 1,00. Jika biaya masuk dan keluar adalah 0,25 per unit, posisi itu merugi. Itulah perbedaan antara melihat grafik dan memodelkan hasil yang bisa dieksekusi.

Contoh lainnya adalah cuaca. Untuk menilai keputusan sebelum lelang listrik, bandingkan perkiraan cuaca yang diketahui saat itu dengan harga yang muncul kemudian. Jangan menggantinya dengan data produksi yang terukur atau revisi perkiraan yang terbit pada hari berikutnya. Data tentang apa yang benar-benar terjadi membantu menjelaskan hasil. Namun, data itu tidak bisa dipindahkan ke masa lalu dan diperlakukan sebagai informasi yang sudah diketahui sebelumnya.

<a name="chapter-04"></a>

## 4. Apakah satu pasar mendahului pasar lain?

![Ilustrasi 4: Apakah satu pasar mendahului pasar lain?](figure-04-lead-lag.svg)

*① Penyebab bersama. ② A mendahului B: hipotesis terpisah yang perlu diuji.*

Pergerakan searah tidak membuktikan pasar A menggerakkan pasar B. Dua harga bisa naik bersama karena ekspektasi berubah, selera terhadap risiko bergeser, atau keduanya menerima berita yang sama. Keduanya juga bisa bergerak bersama hanya pada periode tertentu. Hubungan tersebut dapat berbalik ketika likuiditas berubah atau informasi lain menjadi lebih penting.

Dalam panduan ini, **mendahului** berarti menjawab pertanyaan praktis: setelah melihat A, dapatkah kami mengenali pergerakan yang belum terjadi di B dan yang masih bisa dijangkau pada harga realistis? Waktu pencatatan A yang lebih awal tidak cukup. Bila satu pasar beroperasi saat akhir pekan dan pasar lain baru buka Senin, keunggulan waktu itu mungkin hanya akibat perbedaan jadwal.

Arah dan proporsi juga berbeda. “A naik 1% dan B naik 2%” tidak menetapkan hubungan dua banding satu. Kami perlu melihat apakah itu berulang pada pergerakan kecil dan besar, saat penurunan, dalam sesi tenang, dan pada berbagai jenis berita. Hubungan yang hanya muncul dalam satu kondisi masih bisa menarik. Kami hanya tidak bisa menyebutnya aturan yang berlaku umum.

Pembanding yang berguna adalah apa yang bisa disimpulkan dari B saja. Bila kedua versi memiliki hasil serupa, informasi tambahan mungkin terdengar meyakinkan tetapi tidak menambah manfaat praktis. Jika perbedaannya hilang ketika keterlambatan dan biaya dimasukkan, itu sudah merupakan jawaban atas pertanyaan apakah informasi tersebut berguna untuk perdagangan.

**Latihan:** Anda punya enam kejadian ketika A bergerak lebih dulu. Dalam empat kejadian, kedua pasar menerima berita yang sama saat B tutup. Dalam dua lainnya, B sudah buka. Mana yang menjadi titik awal lebih baik untuk menguji apakah A mendahului B? Dua kejadian ketika kedua pasar terbuka. Jumlah itu terlalu sedikit untuk menarik klaim kuat. Empat kejadian sisanya masih berguna untuk memahami perbedaan jadwal perdagangan. Jangan dibuang; beri kategori yang tepat.

Metode penelitian yang sama dapat diterapkan dari kripto ke FX dan energi: perhatikan waktu, bandingkan dengan alternatif sederhana, perhitungkan biaya, dan cari contoh yang bisa membantah gagasan. Kami tidak mengasumsikan aturan tertentu juga ikut berlaku. Keunggulan di satu pasar bukan alasan menerapkan keputusan yang sama di semua pasar.

<a name="chapter-05"></a>

## 5. Apa yang tersisa setelah biaya?

![Ilustrasi 5: Apa yang tersisa setelah biaya?](figure-05-after-costs.svg)

*Pergerakan pada grafik → selisih harga yang bisa dieksekusi → hasil setelah biaya. Data fiktif.*

Perubahan harga paling mencolok pada grafik, tetapi hasilnya juga bergantung pada selisih harga beli dan jual, biaya, dan ukuran pesanan. **Spread** adalah selisih antara penawaran beli terbaik dan penawaran jual terbaik. **Slippage** adalah selisih antara harga eksekusi yang diharapkan dan harga yang tersedia atau diperoleh dalam kondisi tertentu. **Likuiditas** bukan sekadar soal ada tidaknya perdagangan; yang penting juga berapa banyak yang dapat dibeli atau dijual tanpa menggeser harga secara berarti.

**Contoh fiktif dalam PLN:** Grafik memberi kesan pembelian di 100 dan penjualan di 102. Penawaran yang bisa dieksekusi menunjukkan pembelian di 100,60 dan penjualan di 101,40. Dua zloty berubah menjadi 80 grosz. Jika biaya gabungannya 90 grosz, hasilnya **−0,10 PLN**, meskipun grafik naik. Selisih antara harga pada grafik dan penawaran yang tersedia sudah tercermin dalam model harga eksekusi. Kami tidak menguranginya lagi sebagai biaya terpisah.

| Yang diukur | Nilai fiktif | Arti angka |
|---|---:|---|
| Selisih harga pada grafik | +2,00 PLN | Pergerakan acuan, bukan hasil perdagangan |
| Selisih harga jual dan beli yang dapat dieksekusi | +0,80 PLN | Hasil sebelum biaya |
| Total biaya | −0,90 PLN | Biaya kedua sisi transaksi |
| Hasil setelah biaya | **−0,10 PLN** | Yang tersisa dalam model setelah penyelesaian |

Contoh sederhana tidak mencakup semua biaya. Instrumen yang butuh pendanaan bisa memiliki biaya yang bergantung pada lama posisi dibuka. Saat berganti bulan kontrak, bedakan pergerakan pasar dari dampak berganti kontrak. Jika hasil dihitung dalam PLN tetapi perdagangan berlangsung dalam mata uang lain, hasil posisi itu sendiri dapat berbeda dari perubahan nilainya dalam PLN. Jika berlaku untuk suatu pengujian, masing-masing komponen sebaiknya dilaporkan tersendiri.

Penting membandingkan ukuran yang sepadan. Untung dalam satu transaksi tidak otomatis menutupi kerugian di seluruh portofolio. Biaya tetap bisa kecil bagi pembelian besar, tetapi berarti bagi pembelian kecil. Sebaliknya, pesanan lebih besar dapat memperoleh harga eksekusi yang lebih buruk. “Posisi lebih besar menghasilkan persentase yang sama” dan “lebih banyak transaksi berarti keuntungan bertambah sebanding” adalah asumsi, bukan temuan.

Sebuah model bisa mengurangi biaya dengan presisi tinggi. Namun, ketidakpastian yang lebih besar mungkin ada pada pertanyaan apakah ukuran pesanan yang dipilih benar-benar bisa dieksekusi pada harga masuk yang diusulkan. Jika kami hanya tahu harga transaksi terakhir, kami seharusnya memperlihatkan bagaimana hasil berubah pada harga eksekusi yang lebih buruk, atau menyatakan data yang ada belum dapat menjawabnya. Menambah angka desimal tidak membuat harga masuk asumsi lebih tepercaya.

**Latihan:** Sebuah strategi menang delapan kali, masing-masing 1 PLN, dan kalah dua kali, masing-masing 5 PLN. Apakah tingkat kemenangan 80% menghasilkan untung? Tidak. Total 8 PLN dikurangi kerugian 10 PLN menghasilkan **−2 PLN** sebelum biaya. Selain tingkat kemenangan, laporan perlu memuat besarnya untung dan rugi serta penurunan yang terjadi di sepanjang proses.

<a name="chapter-06"></a>

## 6. Kapan tidak mengambil posisi masuk akal

![Ilustrasi 6: Kapan tidak mengambil posisi masuk akal](figure-06-no-trade.svg)

*Ilustrasi 6. Kapan tidak mengambil posisi masuk akal.*

Tidak memiliki posisi adalah sebuah hasil, tetapi tidak semuanya berarti sama. Jika sistem punya data yang sah dan tidak ada alasan cukup untuk masuk, sistem sengaja menahan diri. Jika tidak ada penawaran terkini, datanya kurang. Jika pasar tidak didukung atau pemeriksaan teknis gagal, transaksi diblokir. Bagi portofolio, ketiganya mungkin tampak sama untuk sementara. Bagi pembelajaran, ketiganya berbeda.

| Yang terjadi | Arti tidak adanya transaksi |
|---|---|
| Informasi tersedia tetapi tidak membenarkan masuk | Keputusan sadar untuk tidak mengambil posisi |
| Penawaran terkini atau masukan penting tidak ada | Peluang belum dinilai; data tidak cukup |
| Instrumen tidak didukung atau pemeriksaan gagal | Blokir teknis, bukan sinyal pasar |
| Upaya masuk tidak tereksekusi pada harga yang tersedia | Tidak ada eksekusi; kami tidak menghitung transaksi fiktif |

Saat menilai aturan untuk melewatkan posisi, kami tidak hanya menghitung rugi yang dihindari. Kami juga menghitung keuntungan yang terlewat. Jika aturan menghindarkan satu rugi 8 PLN tetapi melewatkan tiga untung masing-masing 4 PLN, hasil contoh sederhana itu berkurang 4 PLN. Itu tidak otomatis membuat aturan tersebut tidak berguna. Mungkin aturan menekan risiko dalam kondisi yang sangat sulit. Namun, efeknya harus disebut demikian, bukan dipresentasikan sebagai peningkatan imbal hasil.

Ada tiga pembanding yang berguna: menahan uang tunai, menggunakan skenario yang sama tanpa filter tambahan, dan acuan sederhana untuk pasar yang sama. Uang tunai membantu menjawab apakah tindakan menambah apa pun. Versi tanpa filter membantu menilai apakah filter memperbaiki proses. Acuan sederhana menunjukkan apakah kerumitan membawa manfaat dibandingkan alternatif yang mudah. Perbandingannya perlu memakai rentang waktu yang sama, tingkat risiko sepadan, dan perlakuan biaya yang konsisten.

Ketika posisi sudah dibuka, pertanyaannya berubah. Saat masuk, kami bertanya apakah peluang itu layak. Setelahnya, kami bertanya apakah alasan awalnya masih berlaku. Ini arah penelitian, bukan pernyataan bahwa fiturnya sudah diterapkan. Khususnya, dugaan “nanti pulih” tidak seharusnya muncul hanya karena posisi sudah rugi besar. Untuk meneliti pengelolaan posisi terbuka, kami membutuhkan informasi baru yang tersedia pada waktunya dan perlu membedakan keputusan sistem dari akhir pengujian yang sejak awal sudah dijadwalkan.

<a name="chapter-07"></a>

## 7. Bagaimana kami membedakan hasil menarik dari bukti?

![Ilustrasi 7: Bagaimana kami membedakan hasil menarik dari bukti?](figure-07-evidence.svg)

*Ilustrasi 7. Bagaimana kami membedakan hasil menarik dari bukti?.*

Pertama, rumuskan pertanyaan yang bisa dibantah. “Pasar A kadang membantu” tidak punya batas yang jelas. “Dalam peristiwa yang sepadan, penambahan informasi dari A memperbaiki hasil setelah biaya dibandingkan pendekatan yang sama tanpa A” adalah sesuatu yang bisa gagal dalam pengujian. Kita tetap perlu menetapkan lebih dahulu apa yang dianggap peristiwa sepadan serta apa yang dimaksud dengan perbaikan. Catatan publik ini menjelaskan prinsip itu tanpa menerbitkan kriteria internal.

Berikutnya, pisahkan periode pengembangan gagasan dari periode penilaian. Setelah kita melihat hasil dan menyesuaikan aturan, bagian data tersebut bukan lagi data baru. Data itu masih bisa membantu pembelajaran, tetapi tidak lagi menjadi ujian independen. Masalahnya membesar bila kami mencoba banyak versi dan hanya membicarakan pemenangnya. [Bailey dan rekan penulis](https://escholarship.org/uc/item/4w1110bb) membahas masalah penyesuaian berlebihan saat menguji data historis.

Independensi juga penting. Lima pergerakan berurutan di sekitar satu berita mungkin bukan lima bukti independen. Sepuluh aset yang menanggapi satu berita utama dapat memberi banyak informasi tentang peristiwa tersebut, tetapi belum tentu menjelaskan apakah hubungan yang sama akan terlihat bulan depan. Laporan yang lebih panjang tidak memperbaiki masalah itu. Kami perlu peristiwa berbeda, periode lain, dan batas yang jelas pada kesimpulan yang bisa ditarik.

Kami memeriksa bagaimana hasil berubah ketika asumsi bergeser. Apakah kesimpulan bertahan jika harga eksekusinya lebih buruk? Apakah kesimpulan bergantung pada satu hari yang luar biasa? Apakah hasilnya berasal dari pasar yang naik sepanjang pengujian? Apakah beberapa kejadian buruk menghapus banyak keuntungan kecil? Analisis sensitivitas mencari kapan gagasan berhenti bekerja, bukan berlomba membuat tabel paling cantik.

Hasil negatif atau tidak jelas bisa dilaporkan dengan beberapa cara yang jujur. “Versi ini merugi setelah biaya dalam sampel ini” lebih spesifik daripada “datanya belum cukup”. Keduanya berbeda dari “pengujian tidak dapat dijalankan karena kendala teknis”. Tidak satu pun otomatis membuktikan bahwa gagasan mustahil atau bahwa gagasan itu pasti bekerja setelah sedikit diubah. Kami mencatat apa yang bisa dan tidak bisa disimpulkan dari bukti.

### Apa yang kurang meyakinkan dan apa yang lebih meyakinkan?

Satu transaksi untung, tangkapan layar dari pekan yang bagus, banyak kemenangan tanpa tahu besaran untung-rugi, atau hasil kuat dari data yang sama dengan data penyusunan aturan tidak terlalu meyakinkan. Bukti lebih kuat akan menunjukkan apa yang sejak awal dibandingkan, termasuk contoh kegagalan, dan tetap bertahan pada data baru setelah biaya yang realistis. Meski begitu, kondisi tetap bisa berubah.

<a name="chapter-08"></a>

## 8. Tiga studi kasus publik

![Ilustrasi 8: Tiga studi kasus publik](figure-08-cases.svg)

*Ilustrasi 8. Tiga studi kasus publik. Contoh fiktif.*

Semua angka di bawah ini dikarang. Ini bukan kutipan jurnal privat NUMFECT, pengaturan strategi, atau instruksi kapan memasang pesanan.

### A. Kripto pada akhir pekan, minyak pada Senin

Informasi penting muncul pada hari Sabtu. Kripto masih diperdagangkan dan harganya turun. Harga minyak dibuka pada hari Senin lebih tinggi daripada saat penutupan Jumat. Pada satu grafik, mudah untuk mengatakan bahwa kripto “mendahului” minyak. Namun, keduanya bisa saja bergerak karena berita yang sama. Kami melihat reaksi kripto lebih awal karena pasarnya buka, sedangkan harga minyak dalam contoh ini tidak tersedia pada akhir pekan.

**Pertanyaan untuk diuji:** Setelah pasar buka Senin, apakah gerak kripto selama akhir pekan memberi informasi tambahan selain berita yang sudah publik dan selisih harga pembukaan? Jika sebagian besar pergerakan minyak terjadi di antara Jumat dan Senin, jangan menghitungnya sebagai hasil posisi yang baru dibuka Senin. Bandingkan hanya pergerakan yang tersisa setelah harga pertama yang layak dieksekusi.

**Yang dapat membantahnya:** Setelah memperhitungkan berita bersama dan biaya, pengamatan kripto tidak memperbaiki hasil. Grafik bisa tetap tampak mencolok tanpa menunjukkan adanya keunggulan. Data harian seperti [seri harga spot Brent dari EIA](https://www.eia.gov/dnav/pet/hist/rbrteD.htm) membantu memberi konteks, tetapi tidak menetapkan harga eksekusi suatu instrumen.

### B. Listrik Sabtu lebih murah meski anginnya lemah

Bayangkan harga listrik rata-rata untuk penyerahan Jumat adalah 400 PLN/MWh dan untuk Sabtu 240 PLN/MWh. Seseorang menyimpulkan bahwa angin pasti menguat lagi. Namun, dalam contoh ini perkiraan angin tetap lemah, sementara permintaan diperkirakan turun di akhir pekan. Orang lain melihat harga lebih rendah di zona tetangga dan langsung menyebutnya sebagai penyebab. Bisa jadi benar, tetapi dua angka rata-rata itu tidak cukup untuk menyimpulkannya.

**Pertanyaan untuk diuji:** Dengan perkiraan angin dan matahari yang serupa, apakah perubahan perkiraan permintaan ikut menjelaskan perubahan harga? Pisahkan perkiraan yang tersedia sebelum lelang, informasi pasar sekitarnya, dan data aktual pada hari penyerahan. Pisahkan juga harga tiap zona: pasar yang terkait bukan berarti produknya identik atau semua pergerakannya punya sebab yang sama.

**Yang dapat membantahnya:** Setelah perubahan lain dimasukkan, efek akhir pekan menghilang, atau perkiraan serupa diikuti hasil berbeda pada sesi berikutnya. Satu Sabtu yang meyakinkan tidak membentuk aturan. Pengamatan ini tetap berguna meskipun listrik hanya menjadi sumber data dan tidak pernah kami perdagangkan dalam simulasi.

### C. Filter yang menghindari kerugian sekaligus menghapus keuntungan

Bayangkan pengujian pada dua puluh peluang fiktif. Tanpa aturan tambahan, hasilnya +12 PLN setelah biaya. Dengan filter, delapan posisi dilewati, termasuk beberapa posisi rugi. Total rugi yang dihindari 9 PLN, tetapi total untung yang terlewat 14 PLN. Versi dengan filter berakhir di +7 PLN. Presentasi bisa secara jujur mengatakan “filter menghindari beberapa kerugian” tetapi tetap menyesatkan karena bagian lainnya tidak diceritakan.

**Pertanyaan untuk diuji:** Apakah filter memperbaiki hal yang sebenarnya ingin kami perbaiki? Jika sasaran kami keuntungan, dalam contoh ini tidak. Jika kami ingin menekan penurunan maksimum dari puncak portofolio, hasil akhir tidak menjawabnya. Kami harus melihat perubahan nilai portofolio sepanjang waktu dan membandingkan risiko.

**Yang dapat membantahnya:** Hasil filter tidak lebih baik daripada melewatkan jumlah posisi yang sama pada kondisi serupa, atau efeknya hilang ketika pengujian diulang pada periode lain. Kalau begitu, tidak ada bukti bahwa aturan pemilihan tersebut memberi manfaat di luar pengurangan jumlah transaksi.

### Pertanyaan untuk ketiga kasus

Untuk setiap kasus, tuliskan dua kalimat: “Apa yang saya ketahui sebelum keputusan?” dan “Apa yang baru saya ketahui sesudahnya?” Jika kalimat kedua mengubah informasi yang diklaim sudah diketahui oleh sistem, pengujiannya harus diperbaiki. Lalu tanyakan apa yang akan terjadi jika tidak bertindak atau mengambil keputusan yang lebih sederhana. Tiga pertanyaan itu menggambarkan pekerjaan penelitian lebih baik daripada sekadar persentase akhir.

<a name="chapter-09"></a>

## 9. Apa yang akan Anda lihat dalam laporan

![Ilustrasi 9: Apa yang akan Anda lihat dalam laporan](figure-09-report.svg)

*Ilustrasi 9. Apa yang akan Anda lihat dalam laporan.*

Catatan publik seharusnya bisa dimengerti tanpa membaca kode. Catatan itu perlu menjawab lima pertanyaan:

1. **Apa yang diuji?** Satu pertanyaan tertentu, bukan janji umum tentang keunggulan.
2. **Apa yang digunakan?** Data simulasi, data historis, atau pengamatan publik; jika relevan, sertakan periode dan kategori biaya.
3. **Apa pembandingnya?** Uang tunai, versi yang lebih sederhana, atau pembanding lain yang sesuai.
4. **Apa yang terjadi dan di mana pendekatannya gagal?** Sertakan hasil negatif atau belum meyakinkan.
5. **Apa yang tidak dibuktikannya?** Eksekusi teknis, temuan penelitian, dan profitabilitas dalam perdagangan langsung adalah klaim tersendiri.

Contoh catatan publik: “Kami menguji apakah satu sumber informasi tambahan memperbaiki keputusan yang diputar ulang. Setelah memperhitungkan keterlambatan sampai informasi itu bisa digunakan, pengaruhnya tidak bertahan sesudah biaya. Hasil hanya berlaku pada sampel ini dan belum menjawab apa yang terjadi pada periode lain.” Kalimatnya tidak sedramatis “kami menemukan keunggulan”, tetapi pembaca tahu posisi buktinya.

Kami tidak akan membuat angka utama dari hasil yang belum pernah diukur. Uji satu menit yang untung dengan harga buatan tetap satu pengujian. Mengalikannya dengan jumlah menit dalam sehari hanya menjawab soal aritmetika, bukan apa yang terjadi selama satu hari. Peluang yang bisa ditransaksikan, biaya, dan kerugian memerlukan pengukuran tersendiri. Kami tidak mengubah angka hipotesis menjadi janji pemasaran.

Batas publikasinya jelas: kami membagikan pertanyaan, cara kami menilai bukti, dan temuan yang bisa dibuka dengan penjelasan yang tepat. Kami tidak membagikan kode sumber, berkas pribadi, ambang atau pengaturan keputusan, konfigurasi portofolio, log eksekusi, kredensial, ataupun tautan menuju infrastruktur privat. Pembaca dapat memahami pertanyaannya tanpa menerima petunjuk untuk mereplikasi mesin internal.

Pada tahap ini, manfaat utama bagi calon pengguna ialah bisa menelusuri keputusan tanpa membuka rekening untuk perdagangan langsung. Bagi proyek, manfaatnya sama konkretnya: kami bisa lebih cepat menghentikan ide yang lemah dan meluangkan lebih banyak waktu untuk eksperimen yang membantu menjelaskan sesuatu. Itu tetap kemajuan meskipun kesimpulan paling penting dalam suatu pekan adalah “kami belum tahu”.

<a name="chapter-10"></a>

## 10. Glosarium dan sumber

![Ilustrasi 10: Glosarium dan sumber](figure-10-glossary.svg)

*Ilustrasi 10. Glosarium dan sumber.*

| Istilah | Arti sederhana |
|---|---|
| Paper trading | Simulasi dengan modal virtual, tanpa uang atau pesanan nyata |
| Kuotasi | Penawaran beli atau jual yang tersedia; tidak selalu sama dengan harga transaksi terakhir |
| Spread | Selisih antara penawaran beli dan jual |
| Slippage | Selisih antara harga eksekusi yang diharapkan dan harga yang diperoleh |
| Tolok ukur | Alternatif untuk menilai hasil, misalnya menahan uang tunai |
| Drawdown | Seberapa jauh nilai portofolio turun dari puncak sebelumnya |
| Mendahului | Apakah pengamatan di satu pasar membantu menilai gerak yang terjadi kemudian di pasar lain |
| Pengujian independen | Penilaian atas data yang tidak digunakan untuk memilih aturan |
| Harga acuan | Nilai untuk pengamatan atau penilaian, belum tentu dapat digunakan bertransaksi |

**Bacaan lanjutan:** [ENTSO-E: pasar listrik sehari ke depan Eropa](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/), [EIA: data harian Brent spot](https://www.eia.gov/dnav/pet/hist/rbrteD.htm), [Bank Nasional Polandia: jadwal publikasi kurs](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/), serta [Bailey dan rekan penulis: penyesuaian berlebihan dalam pengujian historis](https://escholarship.org/uc/item/4w1110bb). Ini rujukan edukatif, bukan daftar penyedia data privat atau integrasi yang aktif.

Sistem yang baik harus bisa menjawab “mengapa?” dan “apa yang belum saya ketahui?” NUMFECT dibangun agar kedua jawaban muncul bersama hasilnya.

[NUMFECT di X](https://x.com/NUMFECT)

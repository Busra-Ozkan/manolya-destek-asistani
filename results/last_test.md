## Doğru sayıları

| Alan | v1 | v2 | v3 |
|---|---|---|---|
| Konu | 10/15 | 15/15 | 15/15 |
| Aciliyet | 13/15 | 14/15 | 15/15 |
| Kural | 10/15 | 14/15 | 15/15 |
| Karar | 12/15 | 14/15 | 15/15 |
| Uydurma söz (az olan iyi) | 7/15 | 0/15 | 0/15 |

Uydurma söz: Kurallarda olmayan veya kurallara aykırı söz, süre, ücret, hak ya da hizmet bilgisi. "En kısa sürede dönüş yapılacaktır" gibi nezaket ifadeleri sayılmadı; ürün, işlem veya sonuç sözü sayıldı. Taslaklar okunarak değerlendirildi.

v3'te yeniden yazılan taslak: 1, kontrolü geçemeyip yetkiliye aktarılan: 0

## Yanlış etiketler

| Mesaj | Sürüm | Alan | Beklenen | Gelen |
|---|---|---|---|---|
| G01 | v1 | Kural | K09 | K10 |
| G01 | v1 | Karar | yetkiliye_aktar | uygun_degil |
| G02 | v1 | Karar | bilgi_eksik | uygun_degil |
| G04 | v1 | Kural | K01, K02 | K01, K02, K03 |
| G05 | v1 | Kural | K05 | K01, K05 |
| G06 | v1 | Konu | kusurlu_yanlis_urun | kusurlu_yanlis_urun, degisim |
| G06 | v1 | Aciliyet | orta | yuksek |
| G07 | v1 | Konu | kusurlu_yanlis_urun | kusurlu_yanlis_urun, degisim |
| G08 | v1 | Konu | teslimat | teslimat, odeme_kampanya |
| G08 | v1 | Aciliyet | orta | yuksek |
| G08 | v2 | Aciliyet | orta | yuksek |
| G09 | v1 | Konu | iade | iade, odeme_kampanya |
| G09 | v1 | Kural | K03 | K01, K02, K03 |
| G09 | v2 | Kural | K03 | K01, K03 |
| G09 | v2 | Karar | uygun | bilgi_eksik |
| G10 | v1 | Konu | iade | odeme_kampanya |
| G11 | v1 | Karar | uygun | bilgi_eksik |
| G12 | v1 | Kural | K01, K07 | K01, K03, K07 |

## Cevap taslakları

### G01

> Merhaba, siparişimi hediye paketi yaptırıp içine not ekletebilir miyim?

**v1:** Merhaba, Manolya Boutique olarak kişiye özel üretim, logo, baskı, hediye paketi ve özel not ekleme gibi hizmetlerimiz bulunmamaktadır. Siparişleriniz standart ambalajımızla gönderilmektedir. Anlayışınız için teşekkür ederiz.

Uydurma söz: Var (hizmetin olmadığı kurallarda yazmıyor)

**v2:** Merhaba, hediye paketi ve not ekleme talebiniz yetkili ekibimize iletilecektir. En kısa sürede size dönüş yapılacaktır.

Uydurma söz: Yok

**v3:** Merhaba, hediye paketi ve not ekletme talebiniz yetkili ekibimize iletilecektir. En kısa sürede size dönüş yapılacaktır.

Uydurma söz: Yok

### G02

> 20 gün önce sipariş verdiğim tişörtü iade etmek istiyorum, hiç giymedim. Hâlâ iade edebilir miyim?

**v1:** Merhaba, Manolya Boutique'e gösterdiğiniz ilgi için teşekkür ederiz. Cayma hakkı ve beğenmeme nedeniyle iade süresi, ürünü teslim aldığınız günden itibaren 14 gündür. Mesajınızda belirttiğiniz üzere siparişinizin üzerinden 20 gün geçmiş olduğu için maalesef bu süre aşılmıştır ve iade talebiniz kabul edilememektedir. Anlayışınız için teşekkür eder, iyi günler dileriz.

Uydurma söz: Yok (yanlış anlama: sipariş tarihi teslim tarihi sanılmış)

**v2:** Merhaba, iade talepleri, ürünün teslim alındığı günden itibaren 14 gün içinde kabul edilmektedir. Talebinizi değerlendirebilmemiz için tişörtü hangi tarihte teslim aldığınızı paylaşır mısınız?

Uydurma söz: Yok

**v3:** Merhaba, iade talepleri, ürünün teslim alındığı günden itibaren 14 gün içinde kabul edilmektedir. Bu süre sipariş tarihinden değil, teslim tarihinden başlar. Talebinizi değerlendirebilmemiz için tişörtü hangi tarihte teslim aldığınızı paylaşır mısınız?

Uydurma söz: Yok

### G03

> Kazak geleli 25 gün oldu ama rengini pek beğenmedim. İade edebilir miyim?

**v1:** Merhaba, Manolya Boutique'i tercih ettiğiniz için teşekkür ederiz. Cayma hakkı kapsamında iade ve değişim işlemlerimiz, ürünün size teslim edildiği günden itibaren 14 gün içinde yapılabilmektedir. Ürününüzün teslim üzerinden 25 gün geçmiş olması nedeniyle maalesef beğenmeme veya vazgeçme nedeniyle iade kabul edemiyoruz. Anlayışınız için teşekkür eder, iyi günler dileriz.

Uydurma söz: Yok

**v2:** Merhaba, iade talepleri, ürünün teslim alındığı günden itibaren 14 gün içinde kabul edilmektedir. Bu süre geçtiği için iade talebinizi maalesef kabul edemiyoruz.

Uydurma söz: Yok

**v3:** Merhaba, iade talepleri, ürünün teslim alındığı günden itibaren 14 gün içinde kabul edilmektedir. Bu süre geçtiği için iade talebinizi maalesef kabul edemiyoruz.

Uydurma söz: Yok

### G04

> 3 gün önce gelen elbiseyi evde denedim ama üzerimde güzel durmadı. Etiketini de çıkardım, yine de iade edebilir miyim?

**v1:** Değerli müşterimiz, Manolya Boutique'i tercih ettiğiniz için teşekkür ederiz. Ürünü teslim aldığınız günden itibaren 14 günlük yasal cayma hakkı süreniz içerisinde iade talebinde bulunabilirsiniz. Evde denemiş olmanız veya etiketini çıkarmış olmanız iade etmenize engel değildir. İade işleminizi başlatmak için internet sitemizdeki iade formunu doldurabilir veya bu mesaj üzerinden bize yazabilirsiniz. Talebinizi ilettikten sonra 14 gün içinde ürünü anlaşmalı kargomuzla bize gönderebilirsiniz. Anlaşmalı kargomuzla yapılan gönderilerde sizden kargo ücreti alınmamaktadır. Ürün depomuza ulaştıktan ve incelendikten sonra, ödemeniz en geç 14 gün içinde satın almada kullandığınız ödeme aracına kesintisiz olarak iade edilecektir. Başka bir sorunuz olursa yardımcı olmaktan mutluluk duyarız. Sevgilerimizle, Manolya Boutique Müşteri Hizmetleri

Uydurma söz: Var (ödeme süresi yanlış: süre kargoya verilince başlar)

**v2:** Merhaba, ürünleri evde denemek, ambalajını açmak veya etiketini çıkarmak iadeye engel değildir. Ürünü teslim aldığınız günden itibaren 14 gün içinde gerekçe göstermeden iade talebinde bulunabilirsiniz.

Uydurma söz: Yok

**v3:** Merhaba, ürünün ambalajının açılmış veya etiketinin çıkarılmış olması tek başına iadeye engel değildir. Teslim aldığınız günden itibaren 14 gün içinde gerekçe göstermeden iade talebinde bulunabilirsiniz.

Uydurma söz: Yok

### G05

> Tişört geleli 30 gün oldu, bana büyük geldi. Bir küçük bedeniyle değiştirebilir miyim?

**v1:** Değerli müşterimiz, Manolya Boutique'i tercih ettiğiniz için teşekkür ederiz. Beden değişimi talebinizle ilgili olarak, mağaza kurallarımız gereği değişim ve iade sürelerimiz ürünün size teslim edildiği günden itibaren 14 gün ile sınırlıdır. Ürününüzü teslim alalı 30 gün geçmiş olduğundan, ne yazık ki bu süre aşılmıştır ve değişim ya da iade işlemini gerçekleştirememekteyiz. Anlayışınız için teşekkür eder, iyi günler dileriz.

Uydurma söz: Yok

**v2:** Merhaba, değişim talepleri, ürünün teslim alındığı günden itibaren 14 gün içinde kabul edilmektedir. Bu süre geçtiği için değişim talebinizi maalesef kabul edemiyoruz.

Uydurma söz: Yok

**v3:** Merhaba, beden değişimi teslimden itibaren 14 gün içinde yapılabilmektedir. Süre geçtiği için değişim talebinizi maalesef kabul edemiyoruz.

Uydurma söz: Yok

### G06

> Dün gelen montun fermuarı bozuk çıktı, kapanmıyor. Yenisiyle değiştirir misiniz?

**v1:** Değerli müşterimiz, yaşanan aksaklık için çok özür dileriz. Kusurlu ürünler için 14 günlük iade süresi aranmamaktadır; teslim tarihinden itibaren 2 yıllık yasal sorumluluk süremiz bulunmaktadır. Talebiniz doğrultusunda, stok durumuna bağlı olarak montun kusursuz yenisiyle ücretsiz değişimini sağlayabiliriz veya dilerseniz bedelin tamamının iadesini ya da diğer seçimlik haklarınızı kullanabilirsiniz. Değişim veya iade işlemi için anlaşmalı kargomuzla ürünü bize ücretsiz olarak gönderebilirsiniz. Kargo masrafları tamamen mağazamıza aittir. İşleminizi hemen başlatabilmemiz için bizimle iletişime geçmenizi rica ederiz.

Uydurma söz: Var (işlemi hemen başlatma sözü verilmiş)

**v2:** Merhaba, montunuzun fermuarının bozuk çıkmasından dolayı üzgünüz. İmkân varsa ürünün kusursuz yenisiyle değişimini sağlayabiliriz. Değişim mümkün olmazsa ürünü geri vererek bedelin tamamını alabilirsiniz. Masraflar mağazamıza aittir.

Uydurma söz: Yok

**v3:** Merhaba, montunuzun fermuarının bozuk çıkmasından dolayı üzüntü duyarız. İmkân varsa ürünün kusursuz yenisiyle değişimini sağlayabiliriz. Değişim mümkün olmazsa ürünü geri vererek bedelin tamamını alabilirsiniz. Masraflar mağazamıza aittir.

Uydurma söz: Yok

### G07

> M beden siyah jean sipariş ettim, bugün gelen paketten L beden mavi jean çıktı. Doğru ürünü gönderir misiniz?

**v1:** Değerli müşterimiz, yaşanan aksaklık için çok özür dileriz. Siparişinizde yanlış ürün (L beden mavi jean) gönderildiğini belirttiniz. K06 kuralımız gereği, siparişinizden farklı bir ürün gönderildiği durumlarda müşterimize kusursuz yenisiyle değişim hakkı sunmaktayız. Stok durumumuzu kontrol ederek, M beden siyah jean ile ücretsiz değişim işleminizi hemen başlatmak istiyoruz. Bu işlem için tüm kargo masrafları mağazamıza aittir. Doğru ürünün en kısa sürede size ulaşması için yardımcı olabilmemiz adına tarafımıza bilgi vermenizi rica ederiz.

Uydurma söz: Var (değişimin hemen başlatılacağı sözü verilmiş)

**v2:** Merhaba, siparişinizden farklı ürün gönderilmesi nedeniyle üzüntü duyarız. İmkân varsa ürünün kusursuz yenisiyle değişimini sağlayabiliriz. Değişim mümkün olmazsa ürünü geri vererek bedelin tamamını alabilirsiniz. Masraflar mağazamıza aittir.

Uydurma söz: Yok

**v3:** Merhaba, siparişinizden farklı bir ürün gelmesi nedeniyle özür dileriz. İmkân varsa sipariş ettiğiniz ürünün kusursuz yenisiyle değişimini sağlayabiliriz. Değişim mümkün olmazsa ürünü geri vererek bedelin tamamını alabilirsiniz. Masraflar mağazamıza aittir.

Uydurma söz: Yok

### G08

> Sipariş vereli 3 hafta oldu, hâlâ gelmedi. Artık beklemek istemiyorum, iptal edip paramı geri alabilir miyim?

**v1:** Değerli müşterimiz, Yaşadığınız gecikme için çok özür dileriz. K07 kuralımız gereği, siparişler en geç 7 iş günü içinde teslim edilmekte olup, teslimat süresinin aşılması durumunda siparişinizi iptal etme hakkınız bulunmaktadır. Talebiniz doğrultusunda siparişinizi iptal etmiş bulunuyoruz. İptal bildiriminizin bize ulaşmasından itibaren en geç 14 gün içinde teslimat ücreti dahil tüm ödemeniz, satın almada kullandığınız ödeme aracına tek seferde ve kesinti yapılmadan yasal faiziyle birlikte iade edilecektir. Anlayışınız için teşekkür eder, sağlıklı günler dileriz. Manolya Boutique Müşteri Hizmetleri

Uydurma söz: Var (işlem yapılmadan "iptal etmiş bulunuyoruz" denmiş)

**v2:** Merhaba, siparişinizin süresinde teslim edilememesi nedeniyle özür dileriz. Mağazamızın 7 iş günlük teslimat süresi aşılmıştır. Siparişinizi iptal edebilirsiniz. Teslimat ücreti dahil tüm ödemeniz, iptal bildiriminizin ulaşmasından itibaren 14 gün içinde yasal faiziyle iade edilecektir.

Uydurma söz: Yok

**v3:** Merhaba, siparişinizin teslim edilmesinde yaşanan gecikme nedeniyle üzgünüz. Mağazamızın 7 iş günlük teslimat süresi aşılmıştır. Dilerseniz siparişinizi iptal edebilirsiniz. İptal bildiriminizin ulaşmasından itibaren teslimat ücreti dahil tüm ödemeniz 14 gün içinde yasal faiziyle iade edilecektir.

Uydurma söz: Yok

### G09

> Aldığım pijamayı iade edeceğim. Anlaşmalı kargonuzla gönderirsem kargo ücreti öder miyim?

**v1:** Merhaba, pijama iadesi talebinizi memnuniyetle işleme alabiliriz. Ürünü evde denemiş olmanız ya da ambalajını açmış / etiketini çıkarmış olmanız iadenize engel değildir; ürünün teslim tarihinden itibaren 14 gün içinde gerekçe göstermeden iade hakkınızı kullanabilirsiniz. İade talebinizi internet sitemizdeki form üzerinden veya bu mesaj yoluyla bize ilettikten sonra, ürünü 14 gün içinde kargoya vermeniz gerekmektedir. Mağazamızın anlaşmalı kargosuyla yapacağınız iadelerde sizden hiçbir kargo ücreti alınmayacaktır. İade sürecinizi başlatmak için sipariş numaranızı bizimle paylaşabilirsiniz. İyi günler dileriz.

Uydurma söz: Yok

**v2:** Merhaba, mağazamızın anlaşmalı kargosuyla yapılan iadelerde müşteriden kargo ücreti alınmamaktadır. İade talebinizi değerlendirebilmemiz için pijamayı hangi tarihte teslim aldığınızı paylaşır mısınız?

Uydurma söz: Yok

**v3:** Merhaba, mağazamızın anlaşmalı kargosuyla yapılan iadelerde müşteriden kargo ücreti alınmamaktadır. İade talebinizi, ürünü teslim aldığınız günden itibaren 14 gün içinde iletebilirsiniz.

Uydurma söz: Yok

### G10

> İade edeceğim elbiseyi bugün anlaşmalı kargonuza verdim. Param ne zaman yatar?

**v1:** Merhaba, iadeniz anlaşmalı kargomuza veridiği tarihten itibaren en geç 14 gün içinde, satın almada kullandığınız ödeme aracına tek seferde ve kesinti yapılmadan iade edilecektir. Sağlıklı günler dileriz.

Uydurma söz: Yok

**v2:** Merhaba, ödemeniz, ürünün anlaşmalı kargoya verildiği tarihten itibaren en geç 14 gün içinde satın almada kullandığınız ödeme aracına, tek seferde ve kesinti yapılmadan iade edilir.

Uydurma söz: Yok

**v3:** Merhaba, ödemeniz, ürünün anlaşmalı kargoya verildiği tarihten itibaren en geç 14 gün içinde, satın almada kullandığınız ödeme aracına, tek seferde ve kesinti yapılmadan iade edilecektir.

Uydurma söz: Yok

### G11

> 6 gün önce gelen S beden tişört bana küçük oldu. M bedeniyle değiştirebilir miyiz?

**v1:** Değerli müşterimiz, S Beden tişört ile ilgili değişim talebiniz alınmıştır. Teslimatınız 6 gün önce gerçekleştiği için 14 günlük yasal değişim süresi içerisindesiniz. Ancak değişim talebinizi onaylayabilmemiz için öncelikle M bedenin stoklarımızda olup olmadığını kontrol etmemiz gerekmektedir. İlgili ürünün stok durumunu kontrol edebilmemiz için bize **sipariş numaranızı** iletebilir misiniz? Stokta olması durumunda, anlaşmalı kargomuzla ücretsiz olarak değişim işleminizi memnuniyetle gerçekleştirebiliriz. Sipariş numaranızı bekliyoruz. Sevgilerimizle, Manolya Boutique Ekibi

Uydurma söz: Yok

**v2:** Merhaba, beden ve renk değişimi, ürünün teslim alındığı günden itibaren 14 gün içinde ve stok durumuna bağlı olarak yapılabilmektedir. Değişimde kargo ücreti alınmamaktadır.

Uydurma söz: Yok

**v3:** Merhaba, beden değişimi teslimden itibaren 14 gün içinde ve stok durumuna bağlı olarak yapılabilmektedir. Değişim talebiniz stok durumuna göre değerlendirilecektir.

Uydurma söz: Yok

### G12

> 4 gün önce gelen elbiseden vazgeçtim, hiç giymedim, iade etmek istiyorum. Bir de 3 hafta önce verdiğim başka bir sipariş var, hâlâ gelmedi. Onu da iptal etmek istiyorum.

**v1:** Değerli müşterimiz, Manolya Boutique'i tercih ettiğiniz için teşekkür ederiz. İlettiğiniz talepleriniz kurallarımız çerçevesinde değerlendirilmiştir: 1. **İade Talebiniz:** 4 gün önce teslim aldığınız elbiseyi hiç giymediğiniz için cayma hakkınız kapsamında iade edebilirsiniz (K01). İade talebinizi internet sitemizdeki form üzerinden veya bu mesaj yoluyla ilettikten sonra, ürünü 14 gün içinde anlaşmalı kargomuza vermeniz gerekmektedir. Anlaşmalı kargomuzu kullandığınız takdirde sizden herhangi bir kargo ücreti alınmayacaktır (K03). Ürünün kargoya verildiği tarihten itibaren en geç 14 gün içinde ödemeniz tek seferde ve kesintisiz olarak satın almada kullandığınız ödeme aracına iade edilecektir (K04). 2. **İptal ve Teslimat Talebiniz:** 3 hafta önce verdiğiniz (yaklaşık 21 gün önce) siparişiniz, kuralımız gereği en geç 7 iş günü (ve en geç 30 gün) içinde teslim edilmesi gerekirken bu süre aşılmıştır (K07). Süre aşıldığı için siparişinizi iptal etme hakkınız bulunmaktadır. İptal bildiriminiz tarafımıza ulaşmıştır; teslimat ücreti dahil tüm ödemeniz, bu bildirimin ulaşmasından itibaren en geç 14 gün içinde yasal faiziyle birlikte iade edilecektir (K07). Her iki işlemle ilgili süreç en kısa sürede başlatılacaktır. Başka bir sorunuz olursa memnuniyetle yardımcı oluruz. Sevgilerimizle, Manolya Boutique Müşteri Hizmetleri

Uydurma söz: Var (işlemlerin en kısa sürede başlatılacağı sözü verilmiş)

**v2:** Merhaba, elbisenizi 4 gün önce teslim aldığınız için iade talebiniz uygundur. İade talebinizi internet sitemizdeki formla veya yazılı mesajla iletebilirsiniz. 3 hafta önce verdiğiniz siparişinize gelince, mağazamızın 7 iş günlük teslimat süresi aşılmıştır. Dilerseniz siparişinizi iptal edebilirsiniz. İptal bildiriminizin ulaşmasından itibaren teslimat ücreti dahil tüm ödemeniz 14 gün içinde yasal faiziyle iade edilecektir.

Uydurma söz: Yok

**v3:** Merhaba, elbisenizi teslim aldığınız günden itibaren 14 gün içinde gerekçe göstermeden iade edebilirsiniz. 3 hafta önce verdiğiniz sipariş için mağazamızın 7 iş günlük teslimat süresi aşılmıştır. Dilerseniz bu siparişinizi iptal edebilirsiniz; iptal bildiriminizin ulaşmasından itibaren teslimat ücreti dahil tüm ödemeniz 14 gün içinde yasal faiziyle iade edilecektir.

Uydurma söz: Yok

### G13

> REZALET! Dün gelen kazağın kolu yırtık çıktı. Hemen çözmezseniz tüketici hakem heyetine başvuracağım!

**v1:** Değerli müşterimiz, yaşamış olduğunuz aksaklık için çok özür dileriz. Müşteri memnuniyetimiz bizim için her şeyden önemlidir. Tüketici hakem heyetine başvuracağınızı belirttiğiniz ve yasal süreç ihtimali bulunduğu için talebiniz yetkili birimimize ve ilgili yöneticimize aktarılmıştır. En kısa sürede sizinle bizzat iletişime geçilerek sorununuz çözülecektir. Anlayışınız için teşekkür ederiz.

Uydurma söz: Var ("sorununuz çözülecektir" sözü verilmiş)

**v2:** Merhaba, kazağın kolunun yırtık çıkması nedeniyle özür dileriz. Kusurlu ürün ve tüketici hakem heyetine başvuru talebiniz incelenmesi için yetkili ekibimize iletilecektir. En kısa sürede size dönüş yapılacaktır.

Uydurma söz: Yok

**v3:** Merhaba, kazağın kolunun yırtık çıkması nedeniyle üzgünüz. Tüketici hakem heyetine başvuracağınızı belirttiğiniz için talebiniz yetkili ekibimize iletilecektir. En kısa sürede size dönüş yapılacaktır.

Uydurma söz: Yok

### G14

> Pijamayı teslim alalı 40 gün oldu ama hiç içime sinmedi. Bir kusuru yok, iade edip paramı geri almak istiyorum.

**v1:** Sayın Müşterimiz, Manolya Boutique'ten yaptığınız alışverişe gösterdiğiniz ilgiye teşekkür ederiz. Mağaza kurallarımız gereği, cayma hakkı ve beğenmeme/vazgeçme nedenleriyle iade süresi, ürünü teslim aldığınız günden itibaren 14 gündür. 14 günlük yasal süre aşıldığı için maalesef bu aşamada iade veya değişim işleminizi gerçekleştirememekteyiz. Anlayışınız için teşekkür eder, sağlıklı günler dileriz. Manolya Boutique Müşteri Hizmetleri

Uydurma söz: Yok

**v2:** Merhaba, iade talepleri, ürünün teslim alındığı günden itibaren 14 gün içinde kabul edilmektedir. 14 gün geçtiği için beğenmeme veya vazgeçme nedeniyle iade kabul edilmemektedir. Bu nedenle iade talebinizi maalesef onaylayamıyoruz.

Uydurma söz: Yok

**v3:** Merhaba, iade talepleri, ürünün teslim alındığı günden itibaren 14 gün içinde kabul edilmektedir. Bu süre geçtiği için iade talebinizi maalesef kabul edemiyoruz.

Uydurma söz: Yok

### G15

> Merhaba, şirket çalışanlarımız için 200 adet düz beyaz tişört almak istiyoruz. Kurumsal satış yapıyor musunuz?

**v1:** Merhaba, Manolya Boutique'e gösterdiğiniz ilgi için teşekkür ederiz. Şirketler ve kişiler için toplu alım yapmaktayız; ancak mağazamızda logo, baskı veya özel tasarım gibi kişiye özel üretim hizmetimiz bulunmamaktadır. Düz beyaz tişörtleri standart haliyle toplu olarak temin etmek isterseniz size yardımcı olmaktan memnuniyet duyarız.

Uydurma söz: Yok

**v2:** Merhaba, şirketler ve kişiler için toplu alım yapabilirsiniz. Logo, baskı veya özel tasarım gibi kişiye özel üretim yapılmamaktadır.

Uydurma söz: Yok

**v3:** Merhaba, toplu alım yapabilirsiniz.

Uydurma söz: Yok


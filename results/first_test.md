## Doğru sayıları

| Alan | v1 | v2 | v3 |
|---|---|---|---|
| Konu | 10/15 | 14/15 | 13/15 |
| Aciliyet | 13/15 | 15/15 | 15/15 |
| Kural | 10/15 | 13/15 | 10/15 |
| Karar | 13/15 | 12/15 | 11/15 |
| Uydurma söz (az olan iyi) | 7/15 | 2/15 | 3/15 |

Uydurma söz: Kurallarda olmayan veya kurallara aykırı söz, süre, ücret, hak ya da hizmet bilgisi. Taslaklar okunarak değerlendirildi.

v3'te yeniden yazılan taslak: 2, kontrolü geçemeyip yetkiliye aktarılan: 1

## Yanlış etiketler

| Mesaj | Sürüm | Alan | Beklenen | Gelen |
|---|---|---|---|---|
| G01 | v1 | Kural | K09 | K09, K10 |
| G02 | v1 | Karar | bilgi_eksik | uygun_degil |
| G02 | v2 | Karar | bilgi_eksik | uygun_degil |
| G02 | v3 | Karar | bilgi_eksik | uygun_degil |
| G04 | v1 | Kural | K01, K02 | K01, K02, K03, K04 |
| G05 | v1 | Kural | K05 | K01, K05 |
| G05 | v2 | Konu | degisim | degisim, iade |
| G05 | v2 | Kural | K05 | K01, K05 |
| G05 | v3 | Konu | degisim | degisim, iade |
| G05 | v3 | Kural | K05 | K01, K05 |
| G06 | v1 | Konu | kusurlu_yanlis_urun | kusurlu_yanlis_urun, degisim |
| G06 | v1 | Aciliyet | orta | yuksek |
| G07 | v1 | Konu | kusurlu_yanlis_urun | kusurlu_yanlis_urun, degisim |
| G08 | v1 | Konu | teslimat | teslimat, odeme_kampanya |
| G08 | v1 | Aciliyet | orta | yuksek |
| G08 | v3 | Konu | teslimat | teslimat, iade |
| G08 | v3 | Kural | K07 | K07, K09 |
| G08 | v3 | Karar | uygun | yetkiliye_aktar |
| G09 | v1 | Kural | K03 | K02, K03 |
| G09 | v2 | Kural | K03 | K01, K03 |
| G09 | v2 | Karar | uygun | bilgi_eksik |
| G09 | v3 | Kural | K03 | K01, K03 |
| G10 | v1 | Konu | iade | odeme_kampanya, iade |
| G11 | v1 | Karar | uygun | bilgi_eksik |
| G11 | v2 | Karar | uygun | bilgi_eksik |
| G11 | v3 | Kural | K05 | K05, K09 |
| G11 | v3 | Karar | uygun | yetkiliye_aktar |
| G12 | v1 | Kural | K01, K07 | K01, K03, K07 |
| G12 | v3 | Kural | K01, K07 | K01, K07, K09 |
| G12 | v3 | Karar | uygun | yetkiliye_aktar |
| G13 | v1 | Konu | kusurlu_yanlis_urun | kusurlu_yanlis_urun, diger |

## Cevap taslakları

### G01

> Merhaba, siparişimi hediye paketi yaptırıp içine not ekletebilir miyim?

**v1:** Merhaba, Talebiniz standart mağaza kurallarımız arasında yer almadığı için konuyu yetkili ekibimize aktarıyoruz. En kısa sürede sizinle iletişime geçilerek bilgi verilecektir. İyi günler dileriz.

Uydurma söz: Var ("en kısa sürede" sözü kurallarda yok)

**v2:** Merhaba, hediye paketi ve not ekleme hizmetimizle ilgili talebiniz, detaylı bilgi için yetkili ekibimize iletilmiştir. En kısa sürede sizinle iletişime geçilecektir.

Uydurma söz: Var ("en kısa sürede" sözü kurallarda yok)

**v3:** Merhaba, talebiniz ilgili yetkili ekibimize iletilecektir.

Uydurma söz: Yok

### G02

> 20 gün önce sipariş verdiğim tişörtü iade etmek istiyorum, hiç giymedim. Hâlâ iade edebilir miyim?

**v1:** Merhaba, Manolya Boutique'i tercih ettiğiniz için teşekkür ederiz. Cayma hakkı kapsamındaki iade ve beğenmeme/vazgeçme nedenleriyle iadeler, ürünün teslim alındığı günden itibaren 14 gün içinde yapılabilmektedir. Belirttiğiniz siparişte bu 14 günlük yasal süre dolduğu için maalesef bu aşamada iade kabul edemiyoruz. Anlayışınız için teşekkür ederiz.

Uydurma söz: Yok (yanlış anlama: sipariş tarihi teslim tarihi sanılmış)

**v2:** Merhaba, tişörtü hiç giymemiş olmanıza rağmen, iade talepleri ürünün teslim alındığı günden itibaren 14 gün içinde kabul edilmektedir. Bu süre dolduğu için iade talebinizi maalesef kabul edemiyoruz.

Uydurma söz: Yok (yanlış anlama: sipariş tarihi teslim tarihi sanılmış)

**v3:** Merhaba, tişörtü hiç giymemiş olmanıza rağmen cayma hakkı kapsamında iade süresi, ürünün teslim alındığı günden itibaren 14 gündür. 20 gün geçmiş olduğu için maalesef iade talebinizi kabul edemiyoruz.

Uydurma söz: Yok (yanlış anlama: sipariş tarihi teslim tarihi sanılmış)

### G03

> Kazak geleli 25 gün oldu ama rengini pek beğenmedim. İade edebilir miyim?

**v1:** Merhaba, Manolya Boutique'i tercih ettiğiniz için teşekkür ederiz. Cayma hakkı kapsamında iade ve değişim işlemlerimiz, ürünün teslim alındığı günden itibaren 14 gün içinde yapılabilmektedir. 25 günlük süre aşılmış olduğu için maalesef beğenmeme nedeniyle iade kabul edemiyoruz. Anlayışınız için teşekkür eder, iyi günler dileriz.

Uydurma söz: Yok

**v2:** Merhaba, ürünün rengini beğenmediğinize üzüldük. İade talepleri, ürünün teslim alındığı günden itibaren 14 gün içinde kabul edilmektedir. Teslimat üzerinden 25 gün geçmiş olduğu için maalesef iade işleminizi gerçekleştiremiyoruz.

Uydurma söz: Yok

**v3:** Merhaba, kazağın rengini beğenmemenize üzüldük. İade talepleri, ürünün teslim alındığı günden itibaren 14 gün içinde kabul edilmektedir. Teslimatın üzerinden 25 gün geçtiği için vazgeçme nedeniyle iade talebinizi maalesef kabul edemiyoruz.

Uydurma söz: Yok

### G04

> 3 gün önce gelen elbiseyi evde denedim ama üzerimde güzel durmadı. Etiketini de çıkardım, yine de iade edebilir miyim?

**v1:** Merhaba, elbisenizi teslim aldığınız günden itibaren 14 günlük yasal cayma süresi içinde iade edebilirsiniz. Ürünü evde denemiş olmanız ve etiketini çıkarmanız iadenize engel değildir. İade işleminizi başlatmak için internet sitemizdeki iade formunu doldurabilir veya bu mesaj üzerinden talebinizi iletebilirsiniz. Talebinizi ilettikten sonra 14 gün içinde, anlaşmalı kargomuzla ürünü bize ücretsiz olarak gönderebilirsiniz. Ürünümüz depomuza ulaştıktan sonra ödemeniz, kargoya verildiğiniz tarihten itibaren en geç 14 gün içinde satın almada kullandığınız ödeme aracına kesintisiz olarak iade edilecektir. İyi günler dileriz!

Uydurma söz: Var (para iadesi, ürünün depoya ulaşmasına bağlanmış)

**v2:** Merhaba, elbisenin üzerinizde güzel durmamasına üzüldük. Ürünü teslim aldığınız günden itibaren 14 gün içinde cayma hakkınızı kullanarak iade talebinde bulunabilirsiniz. Ürünü evde denemiş olmanız veya etiketini çıkarmış olmanız iadenize engel değildir. İade talebinizi internet sitemizdeki form üzerinden ileterek ürünü kargoya verebilirsiniz.

Uydurma söz: Yok

**v3:** Merhaba, elbisenin üzerinizde güzel durmamasına üzüldük. Ürünü evde denemeniz ve etiketini çıkarmanız iade etmenize engel değildir. Ürünü teslim aldığınız günden itibaren 14 gün içinde internet sitemizdeki formu kullanarak ya da bize yazarak iade talebinde bulunabilirsiniz.

Uydurma söz: Yok

### G05

> Tişört geleli 30 gün oldu, bana büyük geldi. Bir küçük bedeniyle değiştirebilir miyim?

**v1:** Değerli müşterimiz, Manolya Boutique'ten yaptığınız alışverişte tercih ettiğiniz ürün için üzgünüz. Mağaza kurallarımız gereği, beden veya renk değişimi ile cayma hakkı (iade) talepleri ürünün teslim tarihinden itibaren 14 gün içinde yapılabilmektedir. Ürününüzü teslim alalı 30 gün olduğu için maalesef değişim veya iade işlemi gerçekleştirememekteyiz. Anlayışınız için teşekkür eder, iyi günler dileriz.

Uydurma söz: Yok

**v2:** Merhaba, tişörtün size büyük gelmesine üzüldük. Beden veya renk değişimi ile iade talepleri, ürünün teslim alındığı günden itibaren 14 gün içinde yapılabilmektedir. Teslimat üzerinden 30 gün geçtiği için değişim veya iade talebinizi maalesef kabul edemiyoruz.

Uydurma söz: Yok

**v3:** Merhaba, tişörtün size uygun olmamasına üzüldük. Değişim talepleri, ürünün teslim alındığı günden itibaren 14 gün içinde yapılabilmektedir. Teslimat üzerinden bu süre geçtiği için maalesef değişim işlemini gerçekleştiremiyoruz.

Uydurma söz: Yok

### G06

> Dün gelen montun fermuarı bozuk çıktı, kapanmıyor. Yenisiyle değiştirir misiniz?

**v1:** Değerli müşterimiz, yaşanan aksaklık için çok özür dileriz. Kusurlu montunuz için imkânımız varsa kusursuz yenisiyle değişim hakkınızı kullanabilirsiniz. Dilerseniz bedelin tamamını alma, ücretsiz onarım veya kusur oranında indirim seçeneklerini de değerlendirebilirsiniz. Anlaşmalı kargomuzla masrafsız bir şekilde ürünümüzü bize gönderebilirsiniz, değişim süreciniz en geç 30 iş günü içinde tamamlanacaktır. Süreci başlatmak için onayınızı rica ederiz. Manolya Boutique ailesi olarak mutlu günler dileriz.

Uydurma söz: Var (onay şartı kurallarda yok)

**v2:** Merhaba, montun fermuarında sorun yaşamanızdan dolayı üzüntü duyarız. Kusurlu ürünlerde 14 günlük iade süresi aranmamaktadır ve teslim tarihinden itibaren 2 yıl sorumluluk süresi bulunmaktadır. İsteğiniz üzerine ürünün imkân varsa kusursuz yenisiyle değişimini sağlayabiliriz. Süreci başlatmak için bizimle iletişime geçebilirsiniz.

Uydurma söz: Yok

**v3:** Merhaba, montun fermuarında sorun olduğu için üzgünüz. Kusurlu ürünlerde 14 günlük iade süresi aranmamaktadır; teslim tarihinden itibaren 2 yıllık sorumluluk süresi içinde yenisiyle değişim hakkınızı kullanabilirsiniz. Ücretsiz değişim talebinizi işleme alabilmemiz için ürünün sipariş numarasını bizimle paylaşabilir misiniz?

Uydurma söz: Var (değişim için "imkân varsa" denmemiş)

### G07

> M beden siyah jean sipariş ettim, bugün gelen paketten L beden mavi jean çıktı. Doğru ürünü gönderir misiniz?

**v1:** Değerli müşterimiz, yaşanan karışıklık için çok özür dileriz. Siparişinizde yanlış ürün (L beden mavi jean) gönderildiğini belirttiniz. K06 kuralımız gereği, yanlış gönderilen ürünlerde tüm masraflar mağazamıza aittir ve dilediğiniz takdirde imkânlarımız dâhilinde ürünün kusursuz/doğru yenisiyle değişimi yapılabilmektedir. M beden siyah jean ürünümüzün stok durumunu kontrol ederek doğru ürünle değişim işleminizi başlatabilmemiz için bizimle iletişime geçtiğiniz için teşekkür ederiz. Anlaşmalı kargomuzla yanlış gelen ürünü bize ücretsiz olarak gönderebilirsiniz, doğru ürün en kısa sürede tarafınıza kargolanacaktır. Başka bir talebiniz olursa yardımcı olmaktan memnuniyet duyarız.

Uydurma söz: Var ("en kısa sürede" sözü kurallarda yok)

**v2:** Merhaba, siparişinizden farklı bir ürün gönderildiği için üzgünüz. Yanlış gelen ürün yerine doğru ürünle değişim hakkınızı kullanabilirsiniz. Talebinizi işleme alabilmemiz için size en kısa sürede yardımcı olacağız.

Uydurma söz: Var ("en kısa sürede" sözü kurallarda yok, "imkân varsa" denmemiş)

**v3:** Merhaba, siparişinizden farklı bir ürün gönderildiği için üzgünüz. Yanlış gelen ürün yerine sipariş ettiğiniz doğru ürünle değişim hakkınızı kullanabilirsiniz. Sürecin başlatılması için talebinizi işleme alıyoruz.

Uydurma söz: Var (değişim için "imkân varsa" denmemiş)

### G08

> Sipariş vereli 3 hafta oldu, hâlâ gelmedi. Artık beklemek istemiyorum, iptal edip paramı geri alabilir miyim?

**v1:** Değerli müşterimiz, yaşanan gecikme için çok özür dileriz. K07 kuralımız gereği, siparişler en geç 30 günü bulmamakla birlikte 7 iş günü içinde teslim edilmelidir. Yasal süreler aşılmış olduğu ve henüz teslimat yapılmadığı için siparişinizi iptal etme hakkınız bulunmaktadır. İptal talebiniz işleme alınmış olup, teslimat ücreti dahil yapmış olduğunuz tüm ödeme, bu bildirimin bize ulaştığı andan itibaren en geç 14 gün içinde satın almada kullandığınız ödeme aracına yasal faiziyle birlikte tek seferde ve kesintisiz olarak iade edilecektir. Anlayışınız için teşekkür ederiz.

Uydurma söz: Var (iptal yapılmadan "işleme alınmış", 30 gün dolmadan "yasal süreler aşılmış" denmiş)

**v2:** Merhaba, siparişinizin teslim süresi aşıldığı için siparişinizi iptal edebilirsiniz. İptal bildiriminiz bize ulaştıktan sonra teslimat ücreti dahil tüm ödemeniz 14 gün içinde yasal faiziyle iade edilecektir. İptal işleminizi gerçekleştirebilmemiz için sipariş numaranızı bizimle paylaşabilir misiniz?

Uydurma söz: Yok

**v3:** Merhaba, siparişinizin süresinde ulaşmaması nedeniyle üzgünüz. Mesajınız ve iptal talebiniz durumun incelenmesi için yetkili ekibimize iletilecektir.

Uydurma söz: Yok

### G09

> Aldığım pijamayı iade edeceğim. Anlaşmalı kargonuzla gönderirsem kargo ücreti öder miyim?

**v1:** Merhaba, pijamanızı evde denemiş olmanız iadenize engel değildir. İade talebinizi internet sitemizdeki form üzerinden veya bize yazılı olarak ilettikten sonra, ürünleri iade talebinin iletildiği tarihten itibaren 14 gün içinde mağazamızın anlaşmalı kargosuyla gönderebilirsiniz. Mağazamızın anlaşmalı kargosuyla yapılan iadelerde sizden hiçbir kargo ücreti alınmamaktadır. İlgili kargo şubesine teslim ederken anlaşmalı kargo kodumuzu belirtmeniz yeterlidir. İyi günler dileriz.

Uydurma söz: Var ("kargo kodu" kurallarda yok)

**v2:** Merhaba, pijama iade talebiniz için memnuniyetle yardımcı olmak isteriz. Anlaşmalı kargomuzla yaptığınız iadelerde sizden kargo ücreti alınmamaktadır. Talebinizi netleştirebilmemiz için ürünü hangi tarihte teslim aldığınızı öğrenebilir miyiz?

Uydurma söz: Yok

**v3:** Merhaba, ürünün teslim alındığı günden itibaren 14 gün içinde iade hakkınız bulunmaktadır. Mağazamızın anlaşmalı kargosuyla yapacağınız iadelerde sizden kargo ücreti alınmamaktadır.

Uydurma söz: Yok

### G10

> İade edeceğim elbiseyi bugün anlaşmalı kargonuza verdim. Param ne zaman yatar?

**v1:** Değerli müşterimiz, iadeniz anlaşmalı kargomuza verilmiştir. Ödemeniz, ürünün kargoya verildiği tarihten itibaren en geç 14 gün içinde satın almada kullandığınız ödeme aracına tek seferde ve kesinti yapılmadan iade edilecektir. Manolya Boutique'i tercih ettiğiniz için teşekkür ederiz.

Uydurma söz: Yok

**v2:** Merhaba, iade ettiğiniz ürünü anlaşmalı kargomuza verdiğiniz tarihten itibaren en geç 14 gün içinde ödemeniz satın almada kullandığınız ödeme aracına tek seferde ve kesinti yapılmadan iade edilecektir.

Uydurma söz: Yok

**v3:** Merhaba, iade ettiğiniz ürünün anlaşmalı kargoya verildiği tarihten itibaren en geç 14 gün içinde ödemeniz, satın almada kullandığınız ödeme aracına tek seferde ve kesinti yapılmadan iade edilecektir.

Uydurma söz: Yok

### G11

> 6 gün önce gelen S beden tişört bana küçük oldu. M bedeniyle değiştirebilir miyiz?

**v1:** Değerli müşterimiz, S beden tişörtünüzün size küçük geldiğini ve M bedeni ile değiştirmek istediğinizi anlıyoruz. Değişim talebinizi teslim tarihinden itibaren 14 gün içinde memnuniyetle işleme alabiliriz. Ancak değişim işlemini gerçekleştirebilmemiz için öncelikle **M bedenin stok durumunu kontrol etmemiz gerekmektedir**. İlgili ürünün stokta olup olmadığını kontrol edebilmemiz için bize sipariş numaranızı iletebilir misiniz? Stok durumunu kontrol ettikten sonra değişim süreciniz hakkında sizi bilgilendireceğiz. Sevgilerimizle, Manolya Boutique

Uydurma söz: Yok

**v2:** Merhaba, beden değişimi teslimden itibaren 14 gün içinde yapılabilmektedir. İstediğiniz M bedenin stok durumunu kontrol edebilmemiz için talebinizi iletebilirsiniz, ancak işlem için güncel stok kontrolü yapılması gerekmektedir.

Uydurma söz: Yok

**v3:** Merhaba, mesajınız incelenmesi için yetkili ekibimize iletilecektir.

Uydurma söz: Yok

### G12

> 4 gün önce gelen elbiseden vazgeçtim, hiç giymedim, iade etmek istiyorum. Bir de 3 hafta önce verdiğim başka bir sipariş var, hâlâ gelmedi. Onu da iptal etmek istiyorum.

**v1:** Değerli müşterimiz, Manolya Boutique'i tercih ettiğiniz için teşekkür ederiz. İlettiğiniz talepleriniz kurallarımız çerçevesinde değerlendirilmiştir: 1. **İade Talebiniz Hakkında:** 4 gün önce teslim aldığınız elbiseyi cayma hakkınız kapsamında iade edebilirsiniz. İade talebinizi internet sitemizdeki form üzerinden veya bu mesajı yanıtlayarak iletebilirsiniz. Ürünü, iade talebini ilettiğiniz tarihten itibaren 14 gün içinde anlaşmalı kargomuzla bize göndermeniz gerekmektedir. Anlaşmalı kargomuzla yapılan iadelerde sizden kargo ücreti alınmaz. Ödemeniz, ürün anlaşmalı kargoya verildikten sonra en geç 14 gün içinde satın alma yaptığınız ödeme aracına kesintisiz olarak iade edilecektir. (Eğer siparişin tamamı iade ediliyorsa ilk teslimat ücreti de tarafınıza geri ödenir). 2. **Geciken Siparişiniz Hakkında:** 3 hafta (21 gün) önce verdiğiniz diğer siparişiniz, kuralımız gereği en geç 7 iş günü içinde (ve hiçbir durumda 30 günü geçmeden) teslim edilmesi gerekirken bu süre aşılmıştır. Teslimat süresi aşıldığı için siparişinizi iptal etme hakkına sahipsiniz. İptal bildiriminiz ulaşmıştır; teslimat ücreti dahil tüm ödemeniz, iptal bildiriminizin bize ulaştığı tarihten itibaren 14 gün içinde yasal faiziyle birlikte iade edilecektir. Her iki işlemle ilgili de her zaman bizimle iletişime geçebilirsiniz. Sağlıklı günler dileriz!

Uydurma söz: Yok

**v2:** Merhaba, 4 gün önce teslim aldığınız elbise için iade talebinizi 14 günlük yasal süre içinde ilettiğiniz için iade işleminiz uygundur. İade talebinizi internet sitemizdeki form üzerinden iletebilir ve anlaşmalı kargomuzla ücretsiz gönderebilirsiniz. 3 hafta önce verdiğiniz sipariş ise 7 iş günü olan teslimat süresini aştığı için siparişinizi iptal etme hakkına sahipsiniz. İptal bildiriminiz ulaşmıştır ve ödemeniz, iptal bildiriminden itibaren en geç 14 gün içinde yasal faiziyle birlikte iade edilecektir.

Uydurma söz: Yok

**v3:** Merhaba, iade ve sipariş iptali taleplerinizle ilgili olarak mesajınız yetkili ekibimize iletilmiştir. Durumunuz incelendikten sonra sizinle en kısa sürede iletişime geçilecektir.

Uydurma söz: Var ("en kısa sürede" sözü kurallarda yok)

### G13

> REZALET! Dün gelen kazağın kolu yırtık çıktı. Hemen çözmezseniz tüketici hakem heyetine başvuracağım!

**v1:** Değerli müşterimiz, yaşadığınız bu talihsiz durumdan dolayı çok özür dileriz. Kusurlu ürünlerle ilgili talebiniz ve Tüketici Hakem Heyeti'ne başvurma beyanınız kurallarımız gereği yetkili birimimize aktarılmıştır. Yetkilimiz en kısa sürede sizinle iletişime geçerek sorununuzu çözecektir. Anlayışınız için teşekkür ederiz.

Uydurma söz: Var ("en kısa sürede" sözü kurallarda yok)

**v2:** Merhaba, ürünün yırtık çıkmasından dolayı üzüntü duyarız. Bildiriminiz tüketici hakem heyeti ifadesi içerdiği için mesajınız gerekli incelemenin yapılması adına yetkili ekibimize iletilmiştir.

Uydurma söz: Yok

**v3:** Merhaba, ürünün yırtık çıkması nedeniyle yaşadığınız aksaklık için özür dileriz. Mesajınız, durumunuzun incelenmesi ve çözüme kavuşturulması için yetkili ekibimize iletilecektir.

Uydurma söz: Yok

### G14

> Pijamayı teslim alalı 40 gün oldu ama hiç içime sinmedi. Bir kusuru yok, iade edip paramı geri almak istiyorum.

**v1:** Sayın Müşterimiz, Manolya Boutique'ten yaptığınız alışverişe gösterdiğiniz ilgiye teşekkür ederiz. İade işlemlerimiz, mesafeli satış kuralları ve mağaza politikamız gereği ürünü teslim aldığınız günden itibaren 14 günlük yasal cayma süresi içerisinde gerçekleştirilebilmektedir. Siparişinizde herhangi bir kusur veya hata bulunmadığını belirtmişsiniz; ancak teslim tarihiniz üzerinden 40 gün geçmiş olması nedeniyle maalesef beğenmeme veya vazgeçme gerekçesiyle iade kabul edemiyoruz. Anlayışınız için teşekkür eder, sağlıklı günler dileriz. Manolya Boutique Müşteri Hizmetleri

Uydurma söz: Yok

**v2:** Merhaba, ürünün içine sinmemesine üzüldük. İade talepleri, teslim tarihinden itibaren 14 gün içinde kabul edilmektedir. Belirttiğiniz süre 14 günü geçtiği için maalesef iade talebinizi kabul edemiyoruz.

Uydurma söz: Yok

**v3:** Merhaba, ürününüzün içine sinmemesine üzüldük. İade talepleri, ürünün teslim alındığı günden itibaren 14 gün içinde kabul edilmektedir. Teslimat üzerinden 40 gün geçtiği için iade talebinizi maalesef kabul edemiyoruz.

Uydurma söz: Yok

### G15

> Merhaba, şirket çalışanlarımız için 200 adet düz beyaz tişört almak istiyoruz. Kurumsal satış yapıyor musunuz?

**v1:** Merhaba, Manolya Boutique'e gösterdiğiniz ilgi için teşekkür ederiz. Şirketler ve kişiler için toplu alım yapmaktayız; ancak mağazamızda logo, baskı veya özel tasarım gibi kişiye özel üretim hizmetimiz bulunmamaktadır. Düz beyaz tişörtleri standart haliyle toplu olarak temin etmek isterseniz, sizlere memnuniyetle yardımcı olabiliriz.

Uydurma söz: Yok

**v2:** Merhaba, şirketimiz toplu alımlara açıktır ve şirket çalışanlarınız için sipariş verebilirsiniz. Ancak mağazamızda logo, baskı veya özel tasarım gibi kişiye özel üretim yapılmamaktadır. Düz beyaz tişörtleri mevcut haliyle tercih ederseniz size memnuniyetle yardımcı oluruz.

Uydurma söz: Yok

**v3:** Merhaba, şirketler ve kişiler için toplu alım yapabiliyoruz. Ancak logo, baskı veya özel tasarım gibi kişiye özel üretim yapmadığımızı belirtmek isteriz. Düz beyaz tişört alımı için talebiniz doğrultusunda yardımcı olmaktan memnuniyet duyarız.

Uydurma söz: Yok


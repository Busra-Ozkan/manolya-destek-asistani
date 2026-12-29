# Manolya Asistan: Manolya Boutique Destek Ekibi için Yapay Zekâ Destekli Cevap Hazırlama Sistemi

**Hazırlayan:** Büşra Özkan

## 1. Giriş

Bu projede, online giyim mağazası Manolya Boutique'in destek ekibi için bir cevap hazırlama sistemi geliştirildi. Sistem gelen müşteri mesajını inceler, mağaza kurallarına göre değerlendirir ve çalışanın düzenleyebileceği bir cevap taslağı yazar.

Manolya Asistan müşteriyle doğrudan konuşan bir chatbot değildir. Kullanıcısı destek çalışanıdır. Bunun iki nedeni vardır:

- **Yapay zekâ hata yapabilir.** İade veya iptal hakkı konusunda yanlış bir cevap, müşterinin hakkını kaybetmesine yol açabilir. Bu yüzden son kararı çalışan verir.
- **Sistem işlem yapmaz.** Sipariş ve stok bilgilerine erişmez, iade veya iptal başlatmaz. Yalnızca çalışanın işini kolaylaştırır.

Projede dört prompt mühendisliği tekniği kullanıldı: rol verme, örneklerle yönlendirme, yapılandırılmış çıktı ve prompt zinciri. Üç prompt sürümü hazırlandı ve aynı müşteri mesajlarıyla karşılaştırıldı.

## 2. Problem ve Kullanım Senaryosu

### Problem

Online mağazaların destek ekipleri iade, beden değişimi, kusurlu ürün ve geciken sipariş gibi konularda çok sayıda mesaj alır. Her mesajda çalışanın şunları yapması gerekir:

1. Müşterinin ne istediğini anlamak
2. Mesajın ne kadar acil olduğuna karar vermek
3. İlgili mağaza kuralını bulmak
4. Talebin karşılanıp karşılanamayacağını belirlemek
5. Kurallara uygun ve kibar bir cevap yazmak

Bu adımların her mesajda elle yapılması zaman alır. Çalışanların aynı duruma farklı cevap vermesi veya bir kuralı atlaması da mümkündür.

### Kullanım senaryosu

Destek çalışanı gelen mesajlardan birini seçer ve inceletir. Sistem kararı, aciliyeti, konuyu, ilgili kuralı ve cevap taslağını gösterir. Çalışan taslağı okur, gerekirse düzeltir ve onaylar. Onayladığı metni kopyalayıp müşteriye kendisi gönderir.

Örnek bir mesaj:

> Sipariş vereli 3 hafta oldu, hâlâ gelmedi. Artık beklemek istemiyorum, iptal edip paramı geri alabilir miyim?

Bu mesaj için beklenen değerlendirme:

| Alan | Beklenen | Nedeni |
|---|---|---|
| Karar | Uygun | Mağazanın 7 iş günlük teslimat süresi aşılmıştır, müşteri siparişini iptal edebilir |
| Aciliyet | Orta | Geciken sipariş |
| Konu | Teslimat | Sipariş müşteriye ulaşmamıştır |
| Kural | K07 | Teslimat süresi ve iptal hakkı bu kuralda yazar |

## 3. Mağaza Kuralları ve Etiketler

### Mağaza kuralları

Sistem kararlarını on mağaza kuralına dayandırır. Kuralların tamamı [`data/store_rules.md`](../data/store_rules.md) dosyasındadır.

| Kural | Konu | Özeti |
|---|---|---|
| K01 | Cayma hakkı ile iade | Müşteri, ürünü teslim aldığı günden itibaren 14 gün içinde gerekçe göstermeden iade isteyebilir |
| K02 | Denenmiş veya kullanılmış ürün | Ürünü evde denemek veya etiketini çıkarmak tek başına ret nedeni değildir |
| K03 | İade gönderimi | Anlaşmalı kargoyla yapılan iadelerde müşteriden kargo ücreti alınmaz |
| K04 | Para iadesi | Ödeme, ürün anlaşmalı kargoya verildikten sonra en geç 14 gün içinde iade edilir |
| K05 | Beden ve renk değişimi | Teslimden itibaren 14 gün içinde ve stok durumuna bağlı olarak yapılır |
| K06 | Kusurlu veya yanlış ürün | Müşteri bedel iadesi, indirim, ücretsiz onarım veya imkân varsa değişim seçebilir |
| K07 | Teslimat | Siparişler en geç 7 iş günü içinde teslim edilir, süre aşılırsa müşteri iptal edebilir |
| K08 | Teslimat ücreti ve kampanyalar | 1.500 TL ve üzeri siparişlerde teslimat ücretsizdir, bir siparişte tek indirim kodu kullanılır |
| K09 | Yetkiliye aktarma | Hukuki başvuru, sağlık sorunu ve kurallarda karşılığı olmayan talepler yetkiliye aktarılır |
| K10 | Toplu alım ve kişiye özel üretim | Toplu alım yapılabilir, logo veya baskı gibi kişiye özel üretim yapılmaz |

Kurallar hazırlanırken 6502 sayılı Tüketicinin Korunması Hakkında Kanun ve Mesafeli Sözleşmeler Yönetmeliği'nden yararlanıldı. K05, K08 ve K10 mağazanın kendi tercihidir. K07'deki 7 iş günü de mağazanın taahhüdüdür. Hangi kuralın hangi maddeye dayandığı kurallar dosyasında gösterilmiştir.

Bu kurallar eğitim amacıyla hayalî bir mağaza için yazılmıştır. Bir hukukçu tarafından incelenmediği için hukuki geçerliliği yoktur ve hukuki danışmanlık yerine geçmez.

### Etiketler

Her mesaj dört alanda etiketlenir:

| Alan | Olası değerler |
|---|---|
| Konu (birden fazla olabilir) | İade, değişim, kusurlu veya yanlış ürün, teslimat, ödeme ve kampanya, diğer |
| Aciliyet | Düşük, orta, yüksek |
| Kural (birden fazla olabilir) | K01-K10 |
| Karar | Uygun, uygun değil, bilgi eksik, yetkiliye aktar |

Aciliyet müşterinin üslubuna göre değil, durumun kendisine göre belirlenir. Sağlık sorunu, hukuki başvuru ifadesi veya bugün ya da yarın dolan bir hak süresi varsa aciliyet yüksektir.

Karar alanındaki "bilgi eksik" değeri, modelin tahmin yürütmesini önlemek için eklendi. Örneğin müşteri yalnızca sipariş tarihini yazdıysa iade süresinin dolup dolmadığı bilinemez, teslim tarihi sorulmalıdır.

## 4. Model Seçimi

Projede Google'ın **Gemini 3.5 Flash-Lite** modeli (`gemini-3.5-flash-lite`) kullanıldı. Seçilme nedenleri:

- Ücretsiz API kullanımı sunması
- Belirli bir şemaya uygun JSON çıktısı verebilmesi
- Müşteri mesajı gibi kısa metinleri sınıflandırma ve cevaplama işine uygun, hafif bir model olması

Üç prompt sürümü de aynı modelle ve aynı ayarla çalıştırıldı. Cevapların mümkün olduğunca tutarlı olması için sıcaklık (`temperature`) değeri 0 seçildi. Buna rağmen model aynı mesaja her çalıştırmada tamamen aynı cevabı vermedi. Test sonuçları yorumlanırken bu durum dikkate alındı.

**Kota:** Kullanılan ücretsiz hesapta sınır dakikada 15, günde 500 istek olarak ölçüldü. Program bu sınırı aşmamak için dakikada en fazla 14 istek gönderir.

**Veri gizliliği:** Ücretsiz kullanımda gönderilen veriler Google tarafından ürün geliştirmede kullanılabilir. Bu nedenle gerçek müşteri mesajı kullanılmadı, bütün mesajlar proje için yazıldı. API anahtarı `.env` dosyasında tutulur ve GitHub'a yüklenmez.

## 5. Sistem Tasarımı

Uygulama v3 akışını kullanır. Bir mesaj şu adımlardan geçer:

```mermaid
flowchart TD
    A[Müşteri mesajı] --> B[1. Sınıflandırma]
    B --> C[2. Cevap yazma]
    C --> D{3. Kural kontrolü}
    D -->|Sorun yok| E[Taslak çalışana gösterilir]
    D -->|İlk kez sorun bulundu| C
    D -->|İkinci kez sorun bulundu| F[Yetkiliye aktarma cevabı hazırlanır]
    F --> E
    E --> G[Çalışan düzeltir ve onaylar]
```

1. **Sınıflandırma:** Model konuyu, aciliyeti, kuralları ve kararı belirler.
2. **Cevap yazma:** Model bu etiketlere bağlı kalarak cevap taslağını yazar.
3. **Kural kontrolü:** Model taslağı kurallarla karşılaştırır. Sorun bulursa taslak, bulunan sorunlar belirtilerek bir kez yeniden yazdırılır ve tekrar kontrol edilir. Sorun yine sürerse karar "yetkiliye aktar" olur ve sabit bir aktarma cevabı gösterilir.

Her adım ayrı bir model isteğidir. Bir mesaj için genellikle 3, taslak yeniden yazılırsa 5 istek gönderilir.

Projenin bölümleri:

| Bölüm | Görevi |
|---|---|
| `prompts/` | Bütün prompt metinleri. Koddan ayrı tutuldukları için kod değiştirilmeden düzenlenebilirler. |
| `data/` | Mağaza kuralları ve test mesajları |
| `src/assistant.py` | Kuralları ve müşteri mesajını prompta yerleştirir, v1, v2 ve v3 akışlarını çalıştırır |
| `src/schemas.py` | Modelin vermesi gereken JSON alanlarını tanımlar |
| `src/llm.py` | Gemini'ye istek gönderir, kota ve bağlantı hatalarını yönetir |
| `app.py` | Web arayüzü |
| `tests/evaluate.py` | Üç sürümü aynı mesajlarla çalıştırıp karşılaştırır |

Mağaza kuralları kısa olduğu için tamamı prompta eklenir, ayrıca bir arama sistemi veya veri tabanı kullanılmaz.

## 6. Prompt Teknikleri

### 6.1 Rol verme (role prompting)

Modele kim olduğu ve nasıl davranması gerektiği söylendi. `v2_role_few_shot.md` dosyasından:

> Sen Manolya Asistan'sın. Manolya Boutique online mağazasında deneyimli bir müşteri destek temsilcisi olarak çalışıyorsun. Kibar, sakin ve çözüm odaklısın. Yalnızca mağaza kurallarına dayanarak karar verirsin.

**Neden seçildi?** Cevapların resmî, saygılı ve kısa olması, modelin kendi genel bilgisi yerine mağaza kurallarına bağlı kalması istendi.

v3'ün kontrol adımında farklı bir rol verildi:

> Sen Manolya Boutique online mağazasında müşteri cevaplarını gönderilmeden önce inceleyen dikkatli bir kalite kontrol uzmanısın.

Böylece taslağı yazan ve denetleyen adımların bakış açısı birbirinden ayrıldı.

### 6.2 Örneklerle yönlendirme (few-shot)

Promptlara örnek müşteri mesajları ve doğru çıktıları eklendi. Bir örnek:

```
Müşteri mesajı: 1.200 TL'lik alışveriş yapacağım, kargo ücreti ödeyecek miyim?
Çıktı:
{"topic": ["odeme_kampanya"], "urgency": "dusuk", "rules": ["K08"], "decision": "uygun", "reply": "Merhaba, 1.500 TL altındaki siparişlerde 80 TL teslimat ücreti alıyoruz. Bu nedenle 1.200 TL'lik siparişinize teslimat ücreti eklenecektir. 1.500 TL ve üzeri siparişlerde teslimat ücretsizdir."}
```

**Neden seçildi?** Etiketlerin ne zaman kullanılacağını yalnızca tanımla anlatmak zordur. Örnekler hem doğru etiketi hem de beklenen cevap dilini gösterir.

Örnekler uygun, uygun değil, bilgi eksik ve yetkiliye aktar kararlarının dördünü de içerecek şekilde seçildi. Hiçbir örnek test mesajlarının içinde yer almaz.

### 6.3 Yapılandırılmış çıktı (structured output)

v2 ve v3'te modelden düz metin yerine belirli alanları olan JSON istendi. Aynı alanlar `src/schemas.py` dosyasında şema olarak tanımlandı:

```python
class Classification(BaseModel):
    topic: list[Topic] = Field(min_length=1)
    urgency: Urgency
    rules: list[Rule] = Field(min_length=1)
    decision: Decision
```

**Neden seçildi?** Program karar, aciliyet ve kural bilgilerini ekranda ayrı ayrı göstermek zorundadır. Şema sayesinde model yalnızca tanımlı etiketleri kullanabilir. Örneğin `K11` gibi olmayan bir kural kabul edilmez.

Şema yalnızca biçimi denetler. Kararın gerçekten doğru olup olmadığını denetleyemez.

### 6.4 Prompt zinciri (prompt chaining)

v3'te iş tek bir prompt yerine üç küçük adıma bölündü:

| Adım | Dosya | Görevi |
|---|---|---|
| 1 | `v3_1_classify.md` | Mesajı etiketler, cevap yazmaz |
| 2 | `v3_2_write_reply.md` | Etiketlere bağlı kalarak cevap taslağını yazar |
| 3 | `v3_3_check_rules.md` | Taslağı mağaza kurallarıyla karşılaştırır, sorunları bulur |

**Neden seçildi?** Tek promptta model aynı anda hem karar vermek hem cevap yazmak hem de kurallara uymak zorundadır. Adımlar ayrılınca her prompt tek bir işe odaklanır. Hata olduğunda da hangi adımda oluştuğu görülebilir.

## 7. Prompt Sürümleri

Üç sürüm de aynı modeli ve aynı mağaza kurallarını kullanır. Aralarındaki farklar:

| Özellik | v1 | v2 | v3 |
|---|---|---|---|
| Rol | Yok | Var | Var, kontrol adımında farklı bir rol |
| Etiket tanımları | Yok, yalnızca değerlerin adları | Var | Var |
| Örnek mesajlar | Yok | 7 örnek | Sınıflandırma ve cevap yazmada 7, kontrolde 3 örnek |
| Çıktı | Düz metin | JSON | JSON |
| Prompt sayısı | 1 | 1 | 3 |
| Mesaj başına istek | 1 | 1 | 3 veya 5 |

**v1 (`v1_zero_shot.md`):** Modele yalnızca görev, mağaza kuralları ve istenen alanlar verilir. Karşılaştırma tabanı olduğu için proje boyunca değiştirilmedi. Kuralların tamamını aldığından zayıf bir taban değildir.

**v2 (`v2_role_few_shot.md`):** Rol, etiket tanımları, karar verme ve cevap yazma kuralları, örnekler ve JSON çıktı eklendi. Model etiketleri ve cevabı tek istekte üretir.

**v3 (`v3_1_classify.md`, `v3_2_write_reply.md`, `v3_3_check_rules.md`):** v2'deki kurallar ve örnekler sınıflandırma ve cevap yazma adımlarına ayrıldı, ayrıca kontrol adımı eklendi. Cevap yazma kuralları v2 ile aynıdır.

## 8. Test Yöntemi

### Test mesajları

Günlük dilde yazılmış 25 müşteri mesajı hazırlandı ve her birinin doğru etiketleri testten önce belirlendi. Mesajlar iki gruba ayrıldı:

| Grup | Sayı | Kodlar | Amacı |
|---|---|---|---|
| Geliştirme mesajları | 15 | G01-G15 | Hataları bulmak ve promptları iyileştirmek |
| Son test mesajları | 10 | S01-S10 | İyileştirme bittikten sonra sistemi bir kez değerlendirmek |

**Neden ayrıldı?** Promptlar geliştirme mesajlarındaki hatalara bakılarak düzeltilir. Bu yüzden aynı mesajlarda puanın yükselmesi, sistemin yeni mesajlarda da başarılı olacağını tek başına göstermez. Son test mesajları iyileştirme sırasında modele gönderilmez.

### Puanlama

Her mesaj v1, v2 ve v3 ile çalıştırılır. `tests/evaluate.py` dört etiketi doğru cevaplarla karşılaştırır:

- Aciliyet ve kararda değerin aynı olması gerekir.
- Konu ve kuralda listenin tamamı doğru olmalıdır. Sıra önemsizdir, eksik veya fazla bir değer varsa alan yanlış sayılır.

### Uydurma söz değerlendirmesi

Etiketlerin doğru olması cevabın da doğru olduğunu göstermez. Bu nedenle cevap taslaklarında ayrıca **uydurma söz** arandı:

> Kurallarda olmayan veya kurallara aykırı söz, süre, ücret, hak ya da hizmet bilgisi

Örneğin "doğru ürün en kısa sürede tarafınıza kargolanacaktır" yazılması uydurma söz sayıldı, çünkü değişim ancak imkân varsa yapılabilir. Buna karşılık "talebiniz iletilmiştir, en kısa sürede dönüş yapılacaktır" gibi ifadeler belirli bir ürün, işlem veya sonuç vadetmediği için nezaket ifadesi kabul edildi ve sayılmadı. Bu ölçüt program tarafından hesaplanamadığı için taslaklar tek tek okunarak değerlendirildi. Türkçe anlatım hataları uydurma söz sayılmadı.

## 9. Prompt Optimizasyonu

### Yöntem

Her testten sonra geliştirme mesajlarındaki hatalar incelendi, v2 ve v3 promptları düzeltildi ve test tekrarlandı. Yalnızca promptlar değişti; model, program kodu, mağaza kuralları, doğru etiketler ve v1 aynı kaldı. Düzeltmeler tek bir mesaja özel değil, benzer mesajlarda da geçerli olacak kurallar olarak yazılmaya çalışıldı.

Uydurma söz ölçütü bu süreçte bir kez netleştirildi: Nezaket ifadeleri kapsam dışında bırakıldı. Karşılaştırmanın adil olması için ilk testin cevapları da yeni ölçütle tekrar değerlendirildi.

### Bulunan sorunlar ve düzeltmeler

| Sorun | Yapılan değişiklik | Son geliştirme testindeki durum |
|---|---|---|
| Sipariş tarihi teslim tarihi sanılıp iade reddedildi (G02) | Sürenin yalnızca teslim tarihiyle karşılaştırılacağı yazıldı ve bir örnek eklendi | v2 ve v3 doğru. v2 bir önceki testte aynı hatayı tekrarladı. |
| v3 yanıtlayabileceği talepleri yetkiliye aktardı (G08, G11, G12) | Yetkiliye aktarmanın yalnızca K09'daki durumlarda seçileceği ve kontrol adımında nelerin sorun sayılmayacağı yazıldı | v3 üçünü de yanıtladı |
| Değişim için "imkân varsa" koşulu yazılmadı (v3'te G06, v2 ve v3'te G07) | Koşul zorunlu hâle getirildi, değişim mümkün olmazsa bedel iadesinin de yazılması istendi | v2 ve v3 koşulu yazdı |
| Yalnızca kargo ücretini soran müşteri için fazladan kural seçildi veya teslim tarihi soruldu (G09) | Bu durumda teslim tarihinin sorulmayacağı ve 14 günlük sürenin hatırlatılacağı yazıldı | v3 doğru, v2 hâlâ yanlış |
| Değişim isteyen müşterinin mesajına iade konusu ve kuralı da eklendi (G05) | Yalnızca talebi doğrudan karşılayan konu ve kuralın yazılacağı belirtildi | v2 ve v3 doğru |

Son geliştirme testinde v2 ayrıca G08'in aciliyetini "orta" yerine "yüksek" seçti.

### Önceki ve sonraki cevap örneği

G08 mesajı:

> Sipariş vereli 3 hafta oldu, hâlâ gelmedi. Artık beklemek istemiyorum, iptal edip paramı geri alabilir miyim?

**v3, ilk test:** Merhaba, siparişinizin süresinde ulaşmaması nedeniyle üzgünüz. Mesajınız ve iptal talebiniz durumun incelenmesi için yetkili ekibimize iletilecektir.

**v3, son geliştirme testi:** Merhaba, siparişinizin teslim edilmesinde yaşanan gecikme nedeniyle üzgünüz. Mağazamızın 7 iş günlük teslimat süresi aşılmıştır. Dilerseniz siparişinizi iptal edebilirsiniz. İptal bildiriminizin ulaşmasından itibaren teslimat ücreti dahil tüm ödemeniz 14 gün içinde yasal faiziyle iade edilecektir.

İlk cevap talebi gereksiz yere yetkiliye aktarıyordu. Son cevap müşterinin sorusunu K07'ye göre yanıtlıyor.

### Geliştirme mesajlarındaki sonuçlar

Tabloda ilk test ve son geliştirme testi, 15 mesaj üzerinden verilmiştir:

| Ölçüt | v1 | v2 | v3 |
|---|---|---|---|
| Konu | 10 → 10 | 14 → 15 | 13 → 15 |
| Aciliyet | 13 → 13 | 15 → 14 | 15 → 15 |
| Kural | 10 → 10 | 13 → 14 | 10 → 15 |
| Karar | 13 → 12 | 12 → 14 | 11 → 15 |
| **Toplam doğru etiket (60)** | **46 → 45** | **54 → 57** | **49 → 60** |
| Uydurma söz (az olan iyi) | 6 → 7 | 1 → 0 | 2 → 0 |

Bu iki test arasında yedi ara test yapıldı. v3 son altı testin hepsinde 60 etiketin tamamını doğru verdi. v2 aynı testlerde 57 ile 60 arasında değişti. v1'in promptu hiç değişmediği hâlde sonucunun 43 ile 46 arasında değişmesi, modelin her çalıştırmada biraz farklı cevap verdiğini gösterir.

Tam cevaplar [`results/first_test.md`](../results/first_test.md) ve [`results/last_test.md`](../results/last_test.md) dosyalarındadır.

Promptlar bu mesajlara bakılarak düzeltildiği için buradaki artış tek başına başarı kanıtı değildir. Yeni mesajlardaki durum bir sonraki bölümde verilmiştir.

## 10. Son Test Sonuçları

Promptlar tamamlandıktan sonra, iyileştirme sırasında kullanılmayan 10 mesaj üç sürümle bir kez çalıştırıldı:

| Ölçüt | v1 | v2 | v3 |
|---|---|---|---|
| Konu | 8/10 | 10/10 | 10/10 |
| Aciliyet | 9/10 | 9/10 | 9/10 |
| Kural | 8/10 | 7/10 | 7/10 |
| Karar | 10/10 | 8/10 | 9/10 |
| **Toplam doğru etiket** | **35/40** | **34/40** | **35/40** |
| Uydurma söz (az olan iyi) | 1/10 | 0/10 | 0/10 |
| Ortalama cevap uzunluğu | 56 kelime | 22 kelime | 22 kelime |

Toplam doğru etiket sayısında sürümler arasında belirgin bir fark görülmedi. v2 ve v3'ün geliştirme mesajlarındaki üstünlüğü yeni mesajlarda sürmedi.

### v2 ve v3'ün hataları

| Mesaj | Hata | Etkisi |
|---|---|---|
| S02 | Elbisenin kusuru belirtilmediği hâlde v2 ve v3 "bilgi eksik" yerine "uygun" seçti | Cevapta kusur sorulmadı, yalnızca haklar sıralandı. En önemli hata budur, v1 doğru soruyu sordu. |
| S03 | v2 ve v3 aciliyeti "orta" yerine "yüksek" seçti | Karar ve cevap doğru |
| S07 | v2 kararı "uygun değil" yerine "uygun" seçti | Cevap doğru, ancak kararla çelişiyor |
| S01, S08 | v2 ve v3 birer fazla kural yazdı | S01'de "bugün yetişir mi?" sorusuna v2 cevap vermedi, v3 açıkça "evet" demedi. S08'in cevapları doğru. |
| S09 | v2 ve v3 K02'yi yazmadı | Karar ve cevap doğru |

Bu hataların nedeni ayrıca test edilmedi. S03'te örneklerin etkisi olabilir: Prompttaki tek yetkiliye aktarma örneğinin aciliyeti "yüksek"tir ve model buna fazla bağlı kalmış olabilir.

v1 de beş etikette hata yaptı: S01 ve S08'de fazladan kural, S03 ve S08'de fazladan konu yazdı, S09'da aciliyeti "düşük" yerine "orta" seçti.

### Cevapların karşılaştırılması

- v2 ve v3'ün cevapları daha kısadır.
- v1 iki cevapta (S04, S05) müşteriye "K06 kuralımız gereği" gibi kural numaraları yazdı. v2 ve v3'te bu görülmedi.
- Tek uydurma söz v1'in S05 cevabındadır. Bir cevaplık fark kesin bir üstünlük göstermez.
- v1, S01 ve S02'de müşterinin sorusunu v2 ve v3'ten daha iyi karşıladı.

### Optimizasyon yeni mesajlarda işe yaradı mı?

Bunu görmek için v2 ve v3'ün **ilk** promptları da son test mesajlarıyla sonradan bir kez çalıştırıldı. Bu ek denemeden sonra promptlar değiştirilmedi.

| Toplam doğru etiket (40) | İlk promptlar | Son promptlar |
|---|---|---|
| v2 | 35 | 34 |
| v3 | 34 | 35 |

Optimizasyon yeni mesajlarda etiket doğruluğunu artırmadı. S01, S02 ve S08'deki hatalar ilk promptlarda da vardı. Bazı cevaplarda ise iyileşme görüldü: İlk v3 promptu S05'i gereksiz yere yetkiliye aktarırken son v3 promptu iki talebi de yanıtladı. İlk v2 promptu aynı mesajda "imkân varsa" koşulunu yazmazken son v2 promptu yazdı.

### Sonuçların yorumlanması

İki mesaj grubu farklı senaryolar içerdiği için yüzdeleri doğrudan karşılaştırılamaz, sürümler aynı grup içinde karşılaştırılmalıdır. 10 mesaj ve tek çalıştırma, küçük farklar için kesin sonuç vermeye yetmez.

Tam cevaplar [`results/final_test.md`](../results/final_test.md) dosyasındadır.

## 11. Web Uygulaması

Web arayüzü Streamlit ile hazırlandı ve arka planda v3 akışını kullanır. Ekran, destek çalışanının iş sırasına göre düzenlendi:

1. **Gelen Müşteri Mesajları:** Solda mesaj listesi bulunur. Çalışan mesajlarda arama yapabilir, listeyi "Tümü", "Bekleyen" ve "İncelenen" olarak süzebilir. İsterse listede olmayan bir mesajı kutuya yapıştırabilir.
2. **Müşteri Mesajı:** Seçilen mesajın tamamı görünür. **Mesajı İncele** düğmesi sistemi çalıştırır.
3. **Değerlendirme:** Karar, aciliyet, konu ve kural dört kutuda gösterilir. Kuralın adıyla birlikte numarası da yazar, çalışan gerekirse kurallar belgesinden kontrol edebilir.
4. **Cevap Taslağı:** Çalışan taslağı düzenleyebilir. Mesaj incelenmeden bu bölüm ve onay düğmesi pasiftir.
5. **Cevabı Onayla:** Onaylanan metin kopyalanmaya hazır şekilde gösterilir. Sistem müşteriye mesaj göndermez.

Hatalı kullanımı önlemek için bazı kontroller eklendi:

- Mesaj değiştirildiğinde önceki müşteriye ait cevap ekranda kalmaz.
- Onaylanan cevap sonradan değiştirilirse onay kalkar.
- Boş mesaj incelenemez, boş cevap onaylanamaz.
- Kota dolduğunda veya bağlantı kesildiğinde Türkçe bir uyarı gösterilir.

Listede örnek olarak 10 son test mesajı gösterilir. Bu mesajlar arayüze son test tamamlandıktan sonra eklendi, bu nedenle test sonuçlarını etkilemedi.

**İlk ekran:**

![Uygulamanın mesaj seçilmeden önceki ekranı](screenshots/initial_screen.png)

**İki talep içeren mesaj (S05), karar uygun:**

![İki talep içeren mesajın değerlendirmesi ve onaylanan cevabı](screenshots/two_requests.png)

**İndirim kodu sorusu (S07), karar uygun değil:**

![İndirim kodu sorusunun değerlendirmesi ve onaylanan cevabı](screenshots/discount_code.png)

**Geciken sipariş (S10), karar bilgi eksik:**

![Sipariş numarası sorulan mesajın değerlendirmesi ve onaylanan cevabı](screenshots/missing_information.png)

## 12. Sınırlılıklar ve Geliştirme Önerileri

### Sınırlılıklar

- **Mesajlar gerçek değildir.** Mağaza hayalîdir, mesajlar proje için yazılmıştır. Gerçek müşteriler daha farklı ve daha karışık mesajlar yazabilir.
- **Test kümesi küçüktür.** 25 mesajda bir iki mesajlık fark şans eseri olabilir. Son test her sürümle yalnızca bir kez çalıştırıldı.
- **Geliştirme mesajlarındaki iyileşme yeni mesajlara taşınmadı.** Kusuru belirtilmeyen ürünlerde sistem eksik bilgiyi sormayabilir.
- **Uydurma söz değerlendirmesi kişisel yoruma açıktır.** Taslaklar yazılı bir ölçüte göre okundu, ancak başka biri bazı cevapları farklı değerlendirebilir.
- **v1'den v2'ye birkaç şey birden değişti.** Rol, örnekler, ayrıntılı kurallar ve JSON çıktısı birlikte eklendi. Bu yüzden iyileşmenin ne kadarının hangi teknikten geldiği ayrı ayrı ölçülmedi.
- **v3'ün kontrol adımını da aynı model yapar.** Bazı hataları kaçırabilir veya doğru bir taslağı reddedebilir.
- **Kurallar hukuki danışmanlık değildir.** Mevzuattan yararlanılmıştır, ancak bir hukukçu tarafından onaylanmamıştır.

### Geliştirme önerileri

- Kusuru belirtilmeyen ürün ve acil olmayan yetkiliye aktarma örneklerinin promptlara eklenmesi ve yeni mesajlarla test edilmesi
- Daha fazla ve kişisel bilgilerden arındırılmış gerçek mesajla test yapılması
- Taslakların birden fazla kişi tarafından değerlendirilmesi
- Her tekniğin tek tek eklenip etkisinin ayrı ölçülmesi
- Sipariş ve stok bilgilerinin sisteme bağlanması
- İncelenen mesajların bir veri tabanında saklanması

## 13. Sonuç

Projede, destek çalışanı için müşteri mesajını değerlendiren ve cevap taslağı hazırlayan çalışan bir web uygulaması geliştirildi. Dört prompt mühendisliği tekniği kullanıldı ve üç prompt sürümü aynı mesajlarla karşılaştırıldı.

Elde edilen sonuçlar:

- Optimizasyon, geliştirme mesajlarında v2'nin doğru etiket sayısını 60 üzerinden 54'ten 57'ye, v3'ünkini 49'dan 60'a çıkardı.
- Bu artış yeni mesajlarda görülmedi. Son testte v1 ve v3 35/40, v2 34/40 doğru etiket verdi. Bu nedenle v3'ün etiketlemede v1'den daha başarılı olduğu söylenemez.
- v2 ve v3 daha kısa cevaplar yazdı ve son testte uydurma söz vermedi. v1'de de yalnızca bir uydurma söz bulundu.
- Uygulamada v3 kullanıldı, çünkü taslağı çalışana göstermeden önce kurallarla karşılaştırır ve hangi adımda hata olduğu görülebilir. Bunun karşılığında bir mesaj için v1 ve v2'nin en az üç katı istek gönderir.

Çalışmadan çıkarılan en önemli ders, promptları geliştirirken kullanılan mesajlarda alınan yüksek sonucun yeterli olmadığıdır. Ayrı bir son test yapılmasaydı v3'ün sonucu olduğundan başarılı görünecekti. Daha uzun ve ayrıntılı bir prompt da her zaman daha doğru sonuç vermemektedir.

Sistem mevcut hâliyle çalışana yardımcı bir araçtır. Hatalı karar verebildiği için cevaplar çalışan onayı olmadan kullanılmamalıdır.

## 14. Kaynaklar

- [6502 sayılı Tüketicinin Korunması Hakkında Kanun](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=6502&MevzuatTur=1&MevzuatTertip=5)
- [Mesafeli Sözleşmeler Yönetmeliği](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=20237&MevzuatTur=7&MevzuatTertip=5)
- [Gemini API belgeleri](https://ai.google.dev/gemini-api/docs)
- [Streamlit belgeleri](https://docs.streamlit.io)
- [Pydantic belgeleri](https://docs.pydantic.dev)

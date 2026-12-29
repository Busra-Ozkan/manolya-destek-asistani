# Manolya Asistan

**Manolya Boutique Destek Ekibi için Yapay Zekâ Destekli Cevap Hazırlama Sistemi**

Manolya Asistan, online giyim mağazası Manolya Boutique'e gelen müşteri mesajlarını inceler ve mağaza kurallarına uygun bir cevap taslağı hazırlar. Müşteriyle doğrudan konuşan bir chatbot değil, destek çalışanına yardım eden bir asistandır. Yapay zekâ hata yapabildiği için cevabı çalışan kontrol eder, gerekirse düzeltir ve onaylar. Sistem müşteriye kendiliğinden mesaj göndermez.

## Problem ve Çözüm

Online mağazaların destek ekipleri her gün iade, değişim, kusurlu ürün ve geciken sipariş gibi konularda çok sayıda mesaj alır. Çalışanın her mesajda talebi anlaması, doğru kuralı bulması ve kibar bir cevap yazması gerekir. Bu iş zaman alır, yanlış bilgi verilirse müşteri hakkını kaybedebilir.

Manolya Asistan her mesaj için şunları hazırlar:

- **Karar:** Uygun, uygun değil, bilgi eksik veya yetkiliye aktar
- **Aciliyet:** Düşük, orta veya yüksek
- **Konu:** İade, değişim, kusurlu veya yanlış ürün, teslimat, ödeme ve kampanya, diğer
- **Kural:** Kararın dayandığı mağaza kuralı
- **Cevap taslağı:** Çalışanın düzenleyip onaylayacağı metin

## Ekran Görüntüsü

![Manolya Asistan ekranı: iki talep içeren bir mesajın değerlendirmesi ve cevap taslağı](docs/screenshots/two_requests.png)

Bu örnekte müşteri hem yırtık çıkan montunu hem de küçük gelen tişörtünü değiştirmek istiyor. Sistem iki talebi de değerlendirmiş, ilgili kuralları göstermiş ve tek bir cevap taslağı hazırlamıştır.

Diğer ekran görüntüleri [`docs/screenshots/`](docs/screenshots) klasöründedir.

## Nasıl Çalışır?

Uygulama v3 promptlarını kullanır ve her mesajı üç adımda işler:

1. **Sınıflandırma:** Model mesajın konusunu, aciliyetini, ilgili kuralları ve kararı belirler.
2. **Cevap yazma:** Model bu karara ve mağaza kurallarına göre bir cevap taslağı yazar.
3. **Kural kontrolü:** Model taslağı kurallarla karşılaştırır. Sorun bulursa taslak bir kez yeniden yazılır ve tekrar kontrol edilir. Sorun yine sürerse mesaj yetkiliye aktarılır.

Son karar çalışanındır: Taslağı okur, gerekirse düzeltir ve onaylar. Bir mesaj için modele genellikle 3, taslak yeniden yazılırsa 5 istek gönderilir.

## Kullanılan Prompt Teknikleri

| Teknik | Projede nasıl kullanıldı? | Dosya |
|---|---|---|
| Rol verme (role prompting) | Modele müşteri destek temsilcisi veya kalite kontrol uzmanı rolü verildi | `v2_role_few_shot.md` ve `v3_*.md` |
| Örneklerle yönlendirme (few-shot) | Test mesajlarından ayrı hazırlanan örnek mesajlar ve doğru çıktıları eklendi | `v2_role_few_shot.md` ve `v3_*.md` |
| Yapılandırılmış çıktı (structured output) | Cevaplar belirli alanları olan JSON biçiminde istendi ve şemayla denetlendi | v2 ve v3 promptları, `src/schemas.py` |
| Prompt zinciri (prompt chaining) | İş; sınıflandırma, cevap yazma ve kural kontrolü olarak üç adıma bölündü | `v3_1_classify.md`, `v3_2_write_reply.md`, `v3_3_check_rules.md` |

Prompt dosyaları [`prompts/`](prompts) klasöründedir.

## Prompt Sürümleri

| Sürüm | Yaklaşım | Mesaj başına istek |
|---|---|---|
| **v1** | Yalnızca görev, mağaza kuralları ve çıktı biçimi verilir (zero-shot). Karşılaştırma tabanıdır, hiç değiştirilmemiştir. | 1 |
| **v2** | Rol, etiket tanımları, ayrıntılı kurallar, örnekler ve JSON çıktı eklenir. Sınıflandırma ve cevap tek istekte yapılır. | 1 |
| **v3** | v2'deki teknikler üç ayrı prompta bölünür: sınıflandırma, cevap yazma ve kural kontrolü. | 3 veya 5 |

v2 ve v3, geliştirme mesajlarındaki hatalar incelenerek iyileştirildi. Son testten sonra hiçbir prompt değiştirilmedi.

## Test Sonuçları

Her mesajda dört etiket (konu, aciliyet, kural, karar) beklenen cevapla karşılaştırıldı. Cevap taslakları ayrıca okunarak kurallarda olmayan veya kurallara aykırı bir söz içerip içermedikleri değerlendirildi.

### Geliştirme mesajları

Promptları iyileştirmek için kullanılan 15 mesajın sonuçları. Arada yapılan denemeler tabloya alınmamıştır:

| Ölçüt | v1 | v2 | v3 |
|---|---|---|---|
| Doğru etiket, iyileştirmeden önce | 46/60 | 54/60 | 49/60 |
| Doğru etiket, iyileştirmeden sonra | 45/60 | 57/60 | 60/60 |
| Uydurma söz içeren cevap, iyileştirmeden önce | 6/15 | 1/15 | 2/15 |
| Uydurma söz içeren cevap, iyileştirmeden sonra | 7/15 | 0/15 | 0/15 |

### Son test mesajları

Promptları iyileştirirken kullanılmayan 10 mesajın sonuçları:

| Ölçüt | v1 | v2 | v3 |
|---|---|---|---|
| Konu | 8/10 | 10/10 | 10/10 |
| Aciliyet | 9/10 | 9/10 | 9/10 |
| Kural | 8/10 | 7/10 | 7/10 |
| Karar | 10/10 | 8/10 | 9/10 |
| **Toplam doğru etiket** | **35/40** | **34/40** | **35/40** |
| Uydurma söz içeren cevap | 1/10 | 0/10 | 0/10 |
| Ortalama cevap uzunluğu | 56 kelime | 22 kelime | 22 kelime |

### Değerlendirme

- v2 ve v3 geliştirme mesajlarında iyileşti, ancak bu iyileşme yeni mesajların etiketlerinde görülmedi. Son testte üç sürüm birbirine yakın sonuç verdi. Bu nedenle v3'ün etiketlemede v1'den daha iyi olduğu söylenemez.
- v2 ve v3 son testte daha kısa cevaplar yazdı. v1 iki cevapta müşteriye kural numarası yazdı, v2 ve v3 yazmadı. Uydurma sözdeki fark yalnızca bir cevaptır.
- v1'in daha iyi olduğu cevaplar da vardır. Örneğin yalnızca "elbise defolu çıktı" diyen müşteriye v1 sorunun ne olduğunu sordu, v2 ve v3 ise sormadan müşterinin haklarını sıraladı.
- Mesaj sayısı azdır ve model aynı mesaja her çalıştırmada biraz farklı cevap verebilir. Sonuçlar genel bir başarı oranı olarak görülmemelidir.

Uygulamada v3 kullanılır, çünkü cevabı çalışana göstermeden önce kural kontrolünden geçirir. Buna karşılık v1 ve v2'den daha fazla istek gönderir.

Bütün cevaplar [`results/`](results) klasöründedir: `first_test` ve `last_test` geliştirme mesajlarının iyileştirmeden önceki ve sonraki sonucu, `final_test` son test mesajlarının sonucudur.

## Kurulum ve Çalıştırma

Proje Python 3.14 ile geliştirildi. Çalıştırmak için bir Gemini API anahtarı gerekir. Anahtar [Google AI Studio](https://aistudio.google.com) üzerinden ücretsiz alınabilir.

1. Projeyi indirin ve klasörüne girin:

   ```bash
   git clone https://github.com/Busra-Ozkan/manolya-destek-asistani.git
   cd manolya-destek-asistani
   ```

2. Sanal ortamı oluşturup etkinleştirin:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   Windows'ta etkinleştirme komutu: `.venv\Scripts\activate`

3. Gerekli paketleri kurun:

   ```bash
   pip install -r requirements.txt
   ```

4. `.env.example` dosyasını `.env` adıyla kopyalayın ve içine kendi API anahtarınızı yazın:

   ```bash
   cp .env.example .env
   ```

5. Uygulamayı başlatın:

   ```bash
   streamlit run app.py
   ```

   Tarayıcı kendiliğinden açılmazsa terminalde görünen `Local URL` adresine gidin.

### Uygulamanın Kullanımı

1. Soldaki listeden bir müşteri mesajı seçin veya mesajı kutuya yapıştırın. Listede örnek olarak 10 son test mesajı bulunur.
2. **Mesajı İncele** düğmesine basın.
3. Değerlendirmeyi ve cevap taslağını kontrol edin, gerekirse taslağı düzeltin.
4. **Cevabı Onayla** düğmesine basın ve onaylanan metni kopyalayın.

### Testleri Çalıştırma

```bash
python tests/evaluate.py --set dev
python tests/evaluate.py --set final
```

`dev`, promptları iyileştirmek için kullanılan 15 mesajı; `final`, son değerlendirme için ayrılan 10 mesajı test eder. Sonuçlar `results/` klasörüne kaydedilir.

Testler gerçek API isteği gönderir ve günlük kotayı kullanır: `dev` yaklaşık 80, `final` yaklaşık 50 istek. Kota hesaba göre değişebilir.

## Proje Yapısı

```
├── app.py                  Web arayüzü
├── .streamlit/config.toml  Arayüzün renk ayarları
├── data/
│   ├── store_rules.md      Mağaza kuralları ve etiket tanımları
│   ├── dev_messages.json   15 geliştirme mesajı ve doğru etiketleri
│   └── final_messages.json 10 son test mesajı ve doğru etiketleri
├── prompts/                v1, v2 ve v3 promptları
├── src/
│   ├── assistant.py        v1, v2 ve v3 akışları
│   ├── llm.py              Gemini API bağlantısı
│   └── schemas.py          JSON çıktı şemaları
├── tests/
│   └── evaluate.py         Prompt sürümlerini karşılaştıran test
├── results/                Test sonuçları
├── docs/                   Proje raporu ve ekran görüntüleri
├── requirements.txt        Gerekli paketler
└── .env.example            API ayarları için örnek dosya
```

Dosyalarda geçen kodlar:

- **G01-G15:** Geliştirme mesajları
- **S01-S10:** Son test mesajları
- **K01-K10:** Mağaza kuralları

Ayrıntılı anlatım [proje raporundadır](docs/report.md).

## Kullanılan Teknolojiler

- **Python:** Programlama dili
- **Gemini 3.5 Flash-Lite:** Mesajları inceleyen ve cevap yazan dil modeli
- **Streamlit:** Web arayüzü
- **Pydantic:** Model çıktısının biçim denetimi

## Sınırlılıklar

- Manolya Boutique hayalî bir mağazadır, müşteri mesajları bu proje için yazılmıştır.
- Model hatalı karar verebilir. Bu yüzden her cevap çalışan onayından geçer.
- Sistem sipariş ve stok bilgilerine erişmez; iade, iptal veya değişim işlemi yapmaz.
- İncelenen mesajlar kaydedilmez, sayfa yenilenince sıfırlanır.
- Mağaza kuralları hazırlanırken Türkiye'deki tüketici mevzuatından yararlanılmıştır, ancak bu proje hukuki danışmanlık vermez.
- Ücretsiz Gemini API kullanımında gönderilen veriler Google tarafından ürün geliştirmede kullanılabilir. Bu nedenle gerçek müşteri bilgisi girilmemelidir.

## Hazırlayan

- Büşra Özkan

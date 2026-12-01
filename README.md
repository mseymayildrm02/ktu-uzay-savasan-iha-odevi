# GNSS Veri Temizleme ve Dairesel Hedef Yakalama

Bu repoda seçtiğim iki görevin kodları var:

- Görev 1:** GNSS konum verisini temizleme ve interpolasyon (`cleaning.py`)
- Görev 3:** Dairesel hareket eden hedefi yakalama ve saha sınırı kontrolü (`yakalama.py`)

# Dosyalar

```
cleaning.py                     Görev 1 kodu
yakalama.py                     Görev 3 kodu
temel_gorev1_gnss_verisi.csv  Görev 1'in verisi
README.md
```

# Nasıl çalıştırılır?

Gerekli kütüphaneler: `numpy`, `pandas`, `matplotlib`
kütüphaneleriyle matematiksel işlemler ve grafik çizdirmek için gerekli


İkisi de çalışınca grafik penceresi açılıyor. `cleaning.py` ayrıca terminale elenen sıçrama sayısını ve hataları yazıyor.

## Ne yaptım?

**Görev 1: CSV'de GNSS ölçümlerinde 8 tane boş (NaN) satır ve arada birkaç tane ani sıçrama vardı (mesela bir ölçüm gerçek konumdan 70-80 metre uzağa gidiyordu). Her noktayı son geçerli noktayla karşılaştırdım.
Aradaki mesafe eşiği geçiyorsa o noktayı sıçrama sayıp NaN yaptım. Sonra bütün NaN'ları doldurdum. Baştaki ve sondaki boşluklar için `bfill` ve `ffill` kullandım. 
En sonda gerçek rotaya göre ortalama konum hatasını temizlemeden önce ve sonra hesapladım.

**Görev 3: Hedef 30 m yarıçaplı bir daire üzerinde 0.35 rad/s açısal hızla dönüyor. Yani hedefin hızı v = ω·r = 10.5 m/s. Hedefin konumunu `cos` ve `sin` ile her adımda (dt = 0.1 sn) güncelledim.
Drone her adımda hedefin o anki konumuna doğru dönüp sabit 8 m/s hızla ilerliyor. Mesafe 1 m'nin altına inerse vuruş sayıyorum. Her adımda drone'un ±50 m'lik saha sınırının dışına çıkıp çıkmadığını da kontrol ediyorum.

## Nerede zorlandım, nasıl çözdüm?

Görev 1'de ilk yazdığım sıçrama kontrolü işe yaramadı. Temizleme sonrası hata düşeceğine 6.55 m'den 181 m'ye çıktı ve 81 noktanın 60'ı elendi. Nedenini bulmak için veriye tek tek baktım.
Veride 4 satırlık bir NaN boşluğu vardı. Bu sürede araç yaklaşık 30 m ilerliyordu.
Boşluktan sonraki ilk gerçek nokta, son geçerli noktadan 30 m'den fazla uzakta kalıyordu. Kod bunu sıçrama sanıp eliyordu.
Son geçerli nokta da güncellenmediği için sonraki noktaların hepsi aynı sebeple elenmeye devam ediyordu.

Çözüm olarak eşiği sabit bırakmadım. Eşiği, son geçerli noktadan beri geçen adım sayısıyla çarptım (`ESIK_MESAFE * adim`).
Böylece boşluktan sonra araç doğal olarak daha uzağa gitmiş olsa bile nokta geçerli sayılıyor. Gerçek sıçramalar ise (70-80 m) hâlâ yakalanıyor. Sonuçta 5 sıçrama elendi, hata 1.15 m'ye düştü.
Görev 3'de SINIR İHLALİ hatasını almak için değerleri değiştirdim fakat bir türlü istediğim ihlal hatasını alamadım. 
Bunu da normalden bir tık yüksek değerler yerine daha da yüksek değerler vererek hata kontrolünü sağlayabildim.
Formül yazma kısımlarında yapay zeka araçlarından yardım aldığım için ok zorlanmadım bu gibi kısımlarda.

## Sonuçlar

**Görev 1**
- Elenen sıçrama sayısı: 5
- Ortalama konum hatası: 6.55 m (ham veri) -> 1.15 m (temizlenmiş)

**Görev 3**
- Vuruş gerçekleşmedi. Drone 8 m/s, hedef 10.5 m/s hızla gittiği için drone hedefe yetişemiyor ve 60 saniye sonunda döngü bitiyor.
- Drone ±50 m saha sınırını aşmadı, sınır ihlali olmadı.
- Hız farkını fark edince `drone_hiz` değerini artırarak da denedim. Drone hızı hedeften yüksek olunca vuruş gerçekleşiyor.

## Video

https://drive.google.com/file/d/1vhlE1zJLuhHUcWHgIHRr4YVlBQBfV20Q/view?usp=sharing

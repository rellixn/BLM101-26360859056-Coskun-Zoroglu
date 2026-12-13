# Python ile PPM Formatında Görsel Üretici (Pixel Art Generator)

BLM101 Bilgisayar Mühendisliğine Giriş dersi dönem projesi

## Öğrenci Bilgileri

| | |
|---|---|
| **Ad Soyad** | [Coşkun Zoroğlu] |
| **Öğrenci No** | [26360859056] |
| **Ders** | BLM101 Bilgisayar Mühendisliğine Giriş |
| **Üniversite / Bölüm** | Bursa Teknik Üniversitesi, Bilgisayar Mühendisliği |

## Proje Konusu

**2. Proje: Görsel Veri Temsili ve Piksel Sanatı (PPM Formatında Görsel Üretici)**

Ders kitabı referansı: Chapter 1, bölüm 1.4 (Representing Information: Images and Color).

Program, kullanıcının seçtiği desene, boyuta ve renklere göre tamamen kodla bir `.ppm` görüntü dosyası üretir. Dosyayı oluşturmak için Python'ın hazır dosya yazma özelliği kullanılmıştır, hiçbir harici kütüphane gerekmez.

## Repo İçeriği

```
BLM101_OgrenciNo_AdSoyad/
├── src/
│   └── proje.py        # Python kaynak kodu
├── ornekler/           # Örnek çıktıların PNG görselleri (isteğe bağlı)
├── sunum.pdf           # Konu anlatım sunumu
└── README.md           # Bu dosya
```

## Kurulum ve Çalıştırma

**Gereksinimler**

- Python 3.6 veya üzeri (kodda f-string kullanıldığı için)
- Harici kütüphane yok, `pip install` gerekmez

**Çalıştırma**

```bash
python src/proje.py
```

Program çalıştığı klasöre `gorsel.ppm` adlı dosyayı yazar. Her yeni görselde aynı dosyanın üzerine yazılır, bu yüzden saklamak istediğin çıktıyı yeniden adlandır veya başka klasöre kopyala.

**Çıktıyı görüntüleme**

`.ppm` dosyası metin tabanlı bir görüntü formatıdır. GIMP, IrfanView veya XnView gibi PPM destekleyen bir görüntüleyiciyle açılabilir.

## Program Nasıl Kullanılır

1. Program bir desen menüsü gösterir; 1 ile 5 arasında bir sayı girilir.
2. Görselin yüksekliği ve genişliği (piksel cinsinden, pozitif tam sayı) girilir.
3. Desene göre gerekli renkler RGB değerleriyle (0-255) girilir.
4. `gorsel.ppm` oluşturulur ve ekrana "Gorsel olusturuldu" yazılır.
5. Program yeni görsel oluşturmak isteyip istemediğini sorar (`e` / `h`).

| No | Desen | İstenen renk sayısı | Ek girdi |
|----|-------|---------------------|----------|
| 1 | Satranç | 2 | - |
| 2 | Çizgili | 2 | - |
| 3 | Gradyan (geçiş) | 2 | - |
| 4 | Yatay 3 şeritli bayrak | 3 | - |
| 5 | Daire | 2 (daire, zemin) | Oran (0-1) |

Hatalı girdilerde (harf girmek, aralık dışı sayı vb.) program kapanmaz; uyarı verip tekrar sorar.

### Örnek girdiler

| Desen | Boyut (G × Y) | Renkler | Ek |
|-------|---------------|---------|----|
| Satranç | 8 × 8 | 255 255 255 / 0 0 0 | - |
| Çizgili | 12 × 8 | 255 0 0 / 255 255 255 | - |
| Gradyan | 40 × 10 | 255 0 0 / 0 0 255 | - |
| Almanya bayrağı | 30 × 18 | 0 0 0 / 221 0 0 / 255 206 0 | - |
| Japonya bayrağı | 30 × 20 | 188 0 45 (daire) / 255 255 255 (zemin) | Oran 0.6 |

## PPM Formatı

PPM (Portable Pixmap), en basit metin tabanlı renkli görüntü formatlarından biridir. Bu projede `P3` (düz metin / ASCII) sürümü kullanılır. Dosya bir başlık ve piksel verisinden oluşur:

```
P3          <- format işareti (renkli, düz metin)
3 2         <- genişlik ve yükseklik
255         <- bir renk kanalının alabileceği en büyük değer
255 0 0  0 255 0  0 0 255        <- 1. satır: kırmızı, yeşil, mavi
255 255 0  255 255 255  0 0 0    <- 2. satır: sarı, beyaz, siyah
```

Her piksel `R G B` şeklinde üç sayıyla yazılır. Pikseller soldan sağa, yukarıdan aşağıya doğru sırayla dosyaya eklenir. Bu yüzden desen üretmek, iç içe iki döngüyle (önce satırlar, her satırda sütunlar) her pikselin rengini hesaplayıp yazmaktan ibarettir.

## Algoritma ve Kod Açıklaması

### Genel akış

```
Başla
 └─ Dış döngü (kullanıcı çıkana kadar)
     ├─ secim() ile desen numarasını al, 1-5 aralığını kontrol et
     ├─ Yüksekliği ve genişliği al
     ├─ gorsel.ppm dosyasını aç, P3 başlığını yaz
     ├─ Desene göre renkleri al (renksec) ve pikselleri iç içe döngüyle yaz
     ├─ "Gorsel olusturuldu" yaz
     └─ Devam etmek isteyip istemediğini sor (e / h)
```

### Fonksiyonlar

| Fonksiyon | Görevi |
|-----------|--------|
| `kontrol(deger, alt, ust, tip)` | Değerin `alt` ve `ust` sınırları içinde olup olmadığına bakar. Dışındaysa uyarı yazar ve `False`, içindeyse `True` döndürür. `ust` verilmezse sınırsız kabul edilir (`float('inf')`). |
| `sayi_al(isim, alt, ust, ondalik)` | Kullanıcıdan sayı ister. Sayı değilse (`ValueError`) veya sınır dışındaysa geçerli bir değer girilene kadar tekrar sorar. `ondalik=True` ise ondalıklı sayı kabul eder. |
| `renksec(renk)` | Kırmızı, yeşil ve mavi değerlerini 0-255 aralığında `sayi_al` ile alır ve `(R, G, B)` olarak döndürür. |
| `secim()` | Desen menüsünü yazdırır, kullanıcı tam sayı girene kadar tekrar sorar ve seçilen numarayı döndürür. Numaranın 1-5 aralığında olduğu ana döngüde `kontrol` ile denetlenir. |

Doğrulama mantığı tek bir esnek fonksiyonda toplanmıştır: sınırlar parametre olarak verildiği için renk, boyut, oran ve desen seçimi için ayrı kontrol fonksiyonları yazmaya gerek kalmaz.

### Desenlerin mantığı

Tüm desenlerde `satir` 0'dan `yukseklik - 1`'e, `sutun` 0'dan `genislik - 1`'e kadar gider.

**1. Satranç.** Satır ve sütun toplamı çiftse 1. renk, tekse 2. renk yazılır. Yan yana ve alt alta pikseller her zaman farklı renkte olur.

```python
if (satir + sutun) % 2 == 0:   # 1. renk
else:                          # 2. renk
```

**2. Çizgili.** Yalnızca satır numarasına bakılır. Çift satırlar 1. renk, tek satırlar 2. renk olur ve yatay çizgiler oluşur.

```python
if satir % 2 == 0:             # 1. renk
else:                          # 2. renk
```

**3. Gradyan.** Sütun numarası, 0 ile 1 arasında bir orana çevrilir. Her renk kanalı için ilk renkten ikinci renge bu oran kadar ilerlenir. Sol kenar tam 1. renk, sağ kenar tam 2. renk olur.

```python
oran = sutun / (genislik - 1)
kanal = int(kanal1 + (kanal2 - kanal1) * oran)   # R, G ve B için ayrı ayrı
```

**4. Yatay 3 şeritli bayrak.** Yükseklik üçe bölünür: ilk üçte biri 1. renk, ikinci üçte biri 2. renk, kalanı 3. renk olur.

```python
if satir < yukseklik // 3:              # 1. renk
elif satir < 2 * yukseklik // 3:        # 2. renk
else:                                   # 3. renk
```

**5. Daire.** Dairenin merkezi görselin ortasındadır. Her pikselin merkeze uzaklığı Pisagor teoremiyle hesaplanır. Uzaklık yarıçaptan küçükse piksel daire içindedir (1. renk), değilse zemindir (2. renk). Yarıçap, kısa kenarın yarısının kullanıcının girdiği `oran` ile çarpımıdır; böylece daire her zaman görsele sığar.

```python
kucukKenar = min(yukseklik, genislik)
merkezYukseklik = (yukseklik - 1) / 2
merkezGenislik = (genislik - 1) / 2
uzaklik = ((satir - merkezYukseklik) ** 2 + (sutun - merkezGenislik) ** 2) ** 0.5
if uzaklik < kucukKenar / 2 * oran:     # 1. renk (daire)
else:                                   # 2. renk (zemin)
```

## Örnek Çıktılar

<!-- PPM dosyaları GitHub'da görüntülenmez. Çıktıları PNG'ye çevirip ornekler/ klasörüne koy, aşağıdaki satırları kendi dosya adlarınla güncelle. -->

| Satranç | Çizgili | Gradyan |
|---------|---------|---------|
| ![Satranç](ornekler/satranc.png) | ![Çizgili](ornekler/cizgili.png) | ![Gradyan](ornekler/gradyan.png) |

| Almanya bayrağı | Japonya bayrağı |
|-----------------|-----------------|
| ![Almanya](ornekler/almanya.png) | ![Japonya](ornekler/japonya.png) |

## Gereksinimlerin Karşılanması

- [x] Kullanıcıya desen seçenekleri sunulur (5 desen; satranç, çizgili ve gradyan zorunlu olanlardır)
- [x] Kullanıcıdan görsel boyutu ve RGB renk değerleri alınır
- [x] `.ppm` dosyası oluşturulur: başlık satırları (`P3`, genişlik, yükseklik, `255`) ve ardışık döngülerle piksel değerleri yazılır
- [x] Dosya açıldığında seçilen desen görsel olarak görünür
- [x] Kod fonksiyonlarla modüler tutulmuş, kod blokları yorum satırlarıyla açıklanmıştır
- [x] Hatalı girdiler program çökmeden yakalanır

## Geliştirme Fikirleri

- [Buraya kendi fikirlerini yaz]

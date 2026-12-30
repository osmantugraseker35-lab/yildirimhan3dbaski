# Yıldırımhan – 3D Baskı Sergi Maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

SAHA 2026 fuarında sergilenen Yıldırımhan kıtalararası balistik füze maketinin
küçültülmüş, 3D yazıcıyla basılabilir hobi modeli. Model tamamen Blender'da
Python scriptiyle (`yildirimhan.py`) üretilir; standıyla birlikte sergilemek için hazırlanmıştır.

![Stand üzerinde](render_stand_34.png)

| | |
|---|---|
| ![Önden](render_on.png) | ![Yazı ve tuğra](render_yazi.png) |
| ![Burun ve imza](render_burun.png) | ![Motorlar](render_motor.png) |

## Ölçüler

- Füze boyu: **157,5 mm** (motorlar dahil), gövde çapı **13 mm**
- Stand: iki ayak (arka 32 mm, ön 55 mm), füze 25° eğik durur
- Arka ayağın yuvasında bir bandın oturduğu oluk vardır; füze kaymaz, yukarı kaldırınca çıkar
- Ön ayağın tabanında, izleyici tarafının sağ köşesinde küçük kabartma "OTS" imzası vardır

![Parçalar](render_parcalar.png)

Dış görünüş: beyaz gövde ve arka yüz, arka kenarda altın halka, hardal altını bantlar, siyah YILDIRIMHAN yazıları, dört nozul artı (+)
dizilişinde, nozul dışlarında boyuna oluklar. Stand üzerinde en alttaki nozul tabandan yaklaşık 3 mm yukarıdadır.

## Klasörler

| Klasör | İçerik |
|---|---|
| `renksiz_STL/` | **Baskı için** 11 parça (aşağıda) |
| `renkli_OBJ/` | Renkli görünüm (Blender: Dosya → İçe Aktar → Wavefront .obj). `.mtl` dosyası yanında kalmalı |
| `renkli_GLB/` | Aynı parçalar renkli GLB olarak |
| `yildirimhan.blend` | Tam Blender sahnesi |
| `svg/` | Atatürk imzası ve tuğra vektörleri |

## Baskı parçaları (`renksiz_STL/`)

STL'ler basım yönünde kayıtlıdır; hiçbirinde destek gerekmez.

| Dosya | Adet | Tablaya gelen yüz | Destek |
|---|---|---|---|
| `1_burun.stl` | 1 | taban (yuva aşağıda) | yok |
| `2a_govde_alt.stl` | 1 | kesik yüz, motor delikleri yukarıda | yok |
| `2b_govde_ust.stl` | 1 | kesik yüz, burun pimi yukarıda | yok |
| `3_motor_x4.stl` | **4** | nozul ağzı | yok |
| `4_govde_pimi.stl` | 1 | D düzlüğü (yatık) | yok |
| `5a_ayak_arka_taban.stl` | 1 | taban altı | yok |
| `5b_ayak_arka_direk.stl` | 1 | arka düzlük (yatık) | yok |
| `5c_ayak_arka_yuva.stl` | 1 | yuva altı | yok |
| `6a_ayak_on_taban.stl` | 1 | taban altı | yok |
| `6b_ayak_on_direk.stl` | 1 | arka düzlük (yatık) | yok |
| `6c_ayak_on_yuva.stl` | 1 | yuva altı | yok |

Öneriler (0,4 mm uç): 0,12 mm katman, ayaklar %100 doluluk, motorlar yavaş; motor ve direklerde
kenarlık (brim) işe yarar. `2a` ve `2b` de dar ve yüksektir (55 ve 67 mm, taban 14 mm), onlarda da kenarlık kullan.

## Montaj

![Geçmeler](render_montaj.png)

Her parçanın yeri bellidir: pim veya direk ucu yuvasına girer, dibe dayanınca yerine oturmuştur.
D kesitli geçmeler tek yönde girer (düz yüz düz yüze). Ayak direklerinin uçlarında bir köşe de kırıktır, direk düz yüzü öne bakarken girmez. Girmiyorsa zorlama, yönünü kontrol et.

| Geçme | Giriş derinliği |
|---|---|
| Motor pimi (Ø2,8) → `2a` arkasındaki delik | 4 mm |
| `4_govde_pimi` → `2a` ve `2b` | her yarıda 4,8 mm |
| `2b` pimi → burun | 4 mm |
| Direk → taban | 5,2 mm |
| Direk → yuva (alttan) | 5,2 mm |

1. Yapıştırmadan önce boya. Geçme yüzlerine boya sürme.
2. Motorları `2a`nın arkasındaki dört deliğe tak. Delikler artı (+) dizilişindedir: biri yazılı yüz tarafında,
   biri karşısında, ikisi yanlarda.
3. `4_govde_pimi`ni `2a` yuvasına sok.
4. `2b`yi pime geçir; yazılar aynı hizaya gelir.
5. Burnu `2b`nin pimine tak.
6. Arka ayak: kısa direği tabana (düz yüzü arkaya), ARKA yuvayı direğin üstüne geçir.
7. Ön ayak: aynı şekilde uzun direkle; OTS yazılı taban öndedir.
8. Füzeyi yuvalara oturt: arka ayaktaki oluk üçüncü banda denk gelir.

Parçalarda gizli yüzlere ARKA / ON yazılıdır. Yuvaların altındaki delikler:

![Yuvaların altı](render_yuva_alt.png)

Yapıştırıcı: CA (japon). Ayak geçmelerinde her yandan 0,13 mm, gövde ve burunda 0,1 mm, motor
deliklerinde 0,15 mm boşluk vardır; sıkı gelirse pimi hafifçe zımparala. Damlayı yuvanın içine az
koy, birleşme yüzleri tam kapansın.

## Yeniden üretme

Blender 5.3 ile:

```
blender --background --factory-startup --python yildirimhan.py -- <çıktı_klasörü>
```

Script tüm STL/OBJ/GLB dosyalarını, renderları ve `.blend` sahnesini yeniden oluşturur.
Ölçüler ve detaylar scriptin başındaki sabitlerden değiştirilebilir.

## Lisans

- Kod (`yildirimhan.py`): **MIT** – bkz. `LICENSE`
- 3D modeller, renderlar ve diğer dosyalar: **CC BY 4.0** – bkz. `LICENSE-MODELS`
- `svg/imza.svg` (Signature of Mustafa Kemal Atatürk) ve `svg/tugra.svg` (Tughra of Bayezid I):
  Wikimedia Commons'tan alınmıştır, kamu malıdır (public domain).

## Uyarı

Bu proje **resmi değildir**; Milli Savunma Bakanlığı, Roketsan veya başka bir kurumla
bağlantısı yoktur. Yalnızca kamuya açık fuar fotoğraf ve videolarındaki dış görünüşe
bakılarak yapılmış bir **hobi / sergi maketidir**; gerçek sisteme ait hiçbir teknik bilgi içermez.
"Yıldırımhan" adı ve tasarımı ilgili hak sahiplerine aittir.

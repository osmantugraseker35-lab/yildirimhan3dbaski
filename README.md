[English](#english) · [Türkçe](#turkce)

![Stand üzerinde](render_stand_34.png)

| | |
|---|---|
| ![Önden](render_on.png) | ![Yazı ve tuğra](render_yazi.png) |
| ![Burun ve imza](render_burun.png) | ![Motorlar](render_motor.png) |

![Parçalar](render_parcalar.png)

![Geçmeler](render_montaj.png)

![Yuvaların altı](render_yuva_alt.png)

<a id="english"></a>

# Yıldırımhan – 3D-Printable Display Model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

A scaled-down, 3D-printable hobby model of the Yıldırımhan intercontinental ballistic missile
model exhibited at the SAHA 2026 fair. The model is generated entirely in Blender
by a Python script (`yildirimhan.py`); it was made to be displayed with its stand.

## Size

- Missile length: **157.5 mm** (including engines), body diameter **13 mm**
- Stand: two legs (rear 32 mm, front 55 mm), the missile sits at a 25° angle
- The cradle of the rear leg has a groove that a band sits in; the missile does not slide and comes out when lifted
- On the base of the front leg, at the viewer's right corner, is a small raised "OTS" signature

Exterior: white body and rear face, gold ring at the rear edge, mustard gold bands, black YILDIRIMHAN lettering, four nozzles in a plus (+)
layout, lengthwise grooves on the outside of the nozzles. On the stand the lowest nozzle is about 3 mm above the base.

## Folders

| Folder | Contents |
|---|---|
| `renksiz_STL/` | **For printing:** 11 parts (below) |
| `renkli_OBJ/` | Colour view (Blender: File → Import → Wavefront .obj). The `.mtl` file must stay next to it |
| `renkli_GLB/` | The same parts as colour GLB |
| `yildirimhan.blend` | Full Blender scene |
| `svg/` | Vectors of Atatürk's signature and the tughra |

## Print parts (`renksiz_STL/`)

The STLs are saved in print orientation; supports on only for `5a_ayak_arka_taban`, off for all other parts ([BASKI.md](BASKI.md)).

| File | Qty | Face on the bed | Support |
|---|---|---|---|
| `1_burun.stl` | 1 | base (socket down) | none |
| `2a_govde_alt.stl` | 1 | cut face, engine holes up | none |
| `2b_govde_ust.stl` | 1 | cut face, nose pin up | none |
| `3_motor_x4.stl` | **4** | nozzle mouth | none |
| `4_govde_pimi.stl` | 1 | D flat (lying down) | none |
| `5a_ayak_arka_taban.stl` | 1 | bottom of base | on |
| `5b_ayak_arka_direk.stl` | 1 | rear flat (lying down) | none |
| `5c_ayak_arka_yuva.stl` | 1 | bottom of cradle | none |
| `6a_ayak_on_taban.stl` | 1 | bottom of base | none |
| `6b_ayak_on_direk.stl` | 1 | rear flat (lying down) | none |
| `6c_ayak_on_yuva.stl` | 1 | bottom of cradle | none |

Recommendations (0.4 mm nozzle): 0.12 mm layers, 100% infill on the legs, engines slowly; a brim
helps on the engines and posts. `2a` and `2b` are also narrow and tall (55 and 67 mm, base 14 mm), so use a brim on them too.

## Assembly

Every part has a clear place: the pin or post end goes into its socket, and when it hits the bottom it is seated.
D-section joints fit one way only (flat to flat). The ends of the leg posts also have one clipped corner, so a post does not go in with its flat facing forward. If it does not go in, do not force it, check the direction.

| Joint | Insertion depth |
|---|---|
| Engine pin (Ø2.8) → hole at the back of `2a` | 4 mm |
| `4_govde_pimi` → `2a` and `2b` | 4.8 mm in each half |
| `2b` pin → nose | 4 mm |
| Post → base | 5.2 mm |
| Post → cradle (from below) | 5.2 mm |

1. Paint before gluing. Keep paint off the joint faces.
2. Fit the engines into the four holes at the back of `2a`. The holes are in a plus (+) layout: one on the lettered side,
   one opposite, two at the sides.
3. Push `4_govde_pimi` into the socket of `2a`.
4. Put `2b` onto the pin; the lettering lines up.
5. Fit the nose onto the pin of `2b`.
6. Rear leg: put the short post on the base (flat to the back) and the REAR (ARKA) cradle on top of the post.
7. Front leg: the same with the long post; the base with OTS is at the front.
8. Seat the missile in the cradles: the groove of the rear leg lines up with the third band.

The parts are marked ARKA (rear) / ON (front) on hidden faces. The holes under the cradles:

Glue: CA (superglue). Clearance is 0.13 mm per side on leg joints, 0.1 mm on body and nose, 0.15 mm in the engine
holes; if tight, sand the pin lightly. Put only a small drop
inside the socket so the joint faces close fully.

## Regenerating

With Blender 5.3:

```
blender --background --factory-startup --python yildirimhan.py -- <çıktı_klasörü>
```

The script regenerates all STL/OBJ/GLB files, the renders and the `.blend` scene.
Dimensions and details can be changed from the constants at the top of the script.

## License

- Code (`yildirimhan.py`): **MIT** – see `LICENSE`
- 3D models, renders and other files: **CC BY 4.0** – see `LICENSE-MODELS`
- `svg/imza.svg` (Signature of Mustafa Kemal Atatürk) and `svg/tugra.svg` (Tughra of Bayezid I):
  taken from Wikimedia Commons, public domain.

## Notice

This project is **unofficial**; it is not connected with the Ministry of National Defence, Roketsan or any other
organisation. It is a **hobby / display model** made only from the exterior seen in public fair
photos and videos; it contains no technical information about the real system.
The name "Yıldırımhan" and the design belong to their respective rights holders.

---

<a id="turkce"></a>

# Yıldırımhan – 3D Baskı Sergi Maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

SAHA 2026 fuarında sergilenen Yıldırımhan kıtalararası balistik füze maketinin
küçültülmüş, 3D yazıcıyla basılabilir hobi modeli. Model tamamen Blender'da
Python scriptiyle (`yildirimhan.py`) üretilir; standıyla birlikte sergilemek için hazırlanmıştır.

## Ölçüler

- Füze boyu: **157,5 mm** (motorlar dahil), gövde çapı **13 mm**
- Stand: iki ayak (arka 32 mm, ön 55 mm), füze 25° eğik durur
- Arka ayağın yuvasında bir bandın oturduğu oluk vardır; füze kaymaz, yukarı kaldırınca çıkar
- Ön ayağın tabanında, izleyici tarafının sağ köşesinde küçük kabartma "OTS" imzası vardır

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

STL'ler basım yönünde kayıtlıdır; destek yalnız `5a_ayak_arka_taban` için açık, diğer parçalarda kapalı ([BASKI.md](BASKI.md)).

| Dosya | Adet | Tablaya gelen yüz | Destek |
|---|---|---|---|
| `1_burun.stl` | 1 | taban (yuva aşağıda) | yok |
| `2a_govde_alt.stl` | 1 | kesik yüz, motor delikleri yukarıda | yok |
| `2b_govde_ust.stl` | 1 | kesik yüz, burun pimi yukarıda | yok |
| `3_motor_x4.stl` | **4** | nozul ağzı | yok |
| `4_govde_pimi.stl` | 1 | D düzlüğü (yatık) | yok |
| `5a_ayak_arka_taban.stl` | 1 | taban altı | var |
| `5b_ayak_arka_direk.stl` | 1 | arka düzlük (yatık) | yok |
| `5c_ayak_arka_yuva.stl` | 1 | yuva altı | yok |
| `6a_ayak_on_taban.stl` | 1 | taban altı | yok |
| `6b_ayak_on_direk.stl` | 1 | arka düzlük (yatık) | yok |
| `6c_ayak_on_yuva.stl` | 1 | yuva altı | yok |

Öneriler (0,4 mm uç): 0,12 mm katman, ayaklar %100 doluluk, motorlar yavaş; motor ve direklerde
kenarlık (brim) işe yarar. `2a` ve `2b` de dar ve yüksektir (55 ve 67 mm, taban 14 mm), onlarda da kenarlık kullan.

## Montaj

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

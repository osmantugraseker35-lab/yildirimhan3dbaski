[English](#english) · [Türkçe](#turkce)

<a id="english"></a>

# FDM print settings

Pick one file format per row. For PrusaSlicer open the 3MF file and check the object settings against the table. If you use the STL, enter the settings by hand. For quantities and assembly order see the [README](README.md).

Test profile: PrusaSlicer 2.9.8, 0.4 mm nozzle, 0.12 mm layers including the first layer, 100% scale, 3 walls, 5 bottom and top layers, 15% infill. Each file was sliced separately in a 180 × 180 × 180 mm volume. Where support is on, the threshold is 35° and the top contact distance 0.2 mm. Brim values are in mm.

**Set infill to 100% by hand** in the slicer for `5a_ayak_arka_taban`, `5b_ayak_arka_direk`, `5c_ayak_arka_yuva`, `6a_ayak_on_taban`, `6b_ayak_on_direk`, `6c_ayak_on_yuva`. The 3MF files are saved with 15%.

| STL | 3MF | Brim | Support | Walls | Adjustment |
|---|---|---:|---|---|---|
| [1_burun](renksiz_STL/1_burun.stl) | [3MF](PrusaSlicer/1_burun.3mf) | 0 | Off | Arachne | Fine detail |
| [2a_govde_alt](renksiz_STL/2a_govde_alt.stl) | [3MF](PrusaSlicer/2a_govde_alt.3mf) | 5 | Off | Arachne | Fine detail |
| [2b_govde_ust](renksiz_STL/2b_govde_ust.stl) | [3MF](PrusaSlicer/2b_govde_ust.3mf) | 5 | Off | Arachne | — |
| [3_motor_x4](renksiz_STL/3_motor_x4.stl) | [3MF](PrusaSlicer/3_motor_x4.3mf) | 5 | Off | Arachne | — |
| [4_govde_pimi](renksiz_STL/4_govde_pimi.stl) | [3MF](PrusaSlicer/4_govde_pimi.3mf) | 5 | Off | Arachne | — |
| [5a_ayak_arka_taban](renksiz_STL/5a_ayak_arka_taban.stl) | [3MF](PrusaSlicer/5a_ayak_arka_taban.3mf) | 0 | On | Arachne | Fine detail |
| [5b_ayak_arka_direk](renksiz_STL/5b_ayak_arka_direk.stl) | [3MF](PrusaSlicer/5b_ayak_arka_direk.3mf) | 5 | Off | Arachne | Fine detail |
| [5c_ayak_arka_yuva](renksiz_STL/5c_ayak_arka_yuva.stl) | [3MF](PrusaSlicer/5c_ayak_arka_yuva.3mf) | 0 | Off | Arachne | — |
| [6a_ayak_on_taban](renksiz_STL/6a_ayak_on_taban.stl) | [3MF](PrusaSlicer/6a_ayak_on_taban.3mf) | 0 | Off | Arachne | Fine detail |
| [6b_ayak_on_direk](renksiz_STL/6b_ayak_on_direk.stl) | [3MF](PrusaSlicer/6b_ayak_on_direk.3mf) | 5 | Off | Arachne | — |
| [6c_ayak_on_yuva](renksiz_STL/6c_ayak_on_yuva.stl) | [3MF](PrusaSlicer/6c_ayak_on_yuva.3mf) | 0 | Off | Arachne | — |

Choose your own printer and filament profile. Centre on the bed and check the first layer, supports and joints in the preview. Physical printing and assembly have not been tried. Print one small joint pair first.

These settings apply to the ready-made print files in the repository. Running the source scripts again may undo the STL fixes.

---

<a id="turkce"></a>

# FDM baskı ayarları

Her satırdan bir dosya biçimi seçin. PrusaSlicer için 3MF dosyasını açın ve nesne ayarlarını tablodan kontrol edin. STL kullanıyorsanız ayarları elle girin. Adetler ve montaj sırası için [README](README.md) dosyasına bakın.

Deneme profili PrusaSlicer 2.9.8, 0,4 mm uç, ilk katman dahil 0,12 mm katman, %100 ölçek, 3 duvar, 5 alt ve üst katman, %15 dolgu. Her dosya 180 × 180 × 180 mm hacimde ayrı dilimlendi. Destek açık olanlarda eşik 35°, üst temas mesafesi 0,2 mm. Kenarlık değerleri mm cinsindendir.

**Şu parçalarda dilimleyicide dolguyu elle %100 yapın:** `5a_ayak_arka_taban`, `5b_ayak_arka_direk`, `5c_ayak_arka_yuva`, `6a_ayak_on_taban`, `6b_ayak_on_direk`, `6c_ayak_on_yuva`. 3MF dosyaları %15 ile kayıtlıdır.

| STL | 3MF | Kenarlık | Destek | Duvar | Düzenleme |
|---|---|---:|---|---|---|
| [1_burun](renksiz_STL/1_burun.stl) | [3MF](PrusaSlicer/1_burun.3mf) | 0 | Kapalı | Arachne | İnce detay |
| [2a_govde_alt](renksiz_STL/2a_govde_alt.stl) | [3MF](PrusaSlicer/2a_govde_alt.3mf) | 5 | Kapalı | Arachne | İnce detay |
| [2b_govde_ust](renksiz_STL/2b_govde_ust.stl) | [3MF](PrusaSlicer/2b_govde_ust.3mf) | 5 | Kapalı | Arachne | — |
| [3_motor_x4](renksiz_STL/3_motor_x4.stl) | [3MF](PrusaSlicer/3_motor_x4.3mf) | 5 | Kapalı | Arachne | — |
| [4_govde_pimi](renksiz_STL/4_govde_pimi.stl) | [3MF](PrusaSlicer/4_govde_pimi.3mf) | 5 | Kapalı | Arachne | — |
| [5a_ayak_arka_taban](renksiz_STL/5a_ayak_arka_taban.stl) | [3MF](PrusaSlicer/5a_ayak_arka_taban.3mf) | 0 | Açık | Arachne | İnce detay |
| [5b_ayak_arka_direk](renksiz_STL/5b_ayak_arka_direk.stl) | [3MF](PrusaSlicer/5b_ayak_arka_direk.3mf) | 5 | Kapalı | Arachne | İnce detay |
| [5c_ayak_arka_yuva](renksiz_STL/5c_ayak_arka_yuva.stl) | [3MF](PrusaSlicer/5c_ayak_arka_yuva.3mf) | 0 | Kapalı | Arachne | — |
| [6a_ayak_on_taban](renksiz_STL/6a_ayak_on_taban.stl) | [3MF](PrusaSlicer/6a_ayak_on_taban.3mf) | 0 | Kapalı | Arachne | İnce detay |
| [6b_ayak_on_direk](renksiz_STL/6b_ayak_on_direk.stl) | [3MF](PrusaSlicer/6b_ayak_on_direk.3mf) | 5 | Kapalı | Arachne | — |
| [6c_ayak_on_yuva](renksiz_STL/6c_ayak_on_yuva.stl) | [3MF](PrusaSlicer/6c_ayak_on_yuva.3mf) | 0 | Kapalı | Arachne | — |

Kendi yazıcı ve filament profilinizi seçin. Tablaya ortalayıp önizlemede ilk katmanı, destekleri ve geçmeleri kontrol edin. Fiziksel baskı ve montaj denenmedi. Önce küçük bir geçme çifti basın.

Bu ayarlar depodaki hazır baskı dosyaları için geçerlidir. Kaynak betikleri yeniden çalıştırmak STL düzeltmelerini geri alabilir.

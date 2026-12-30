# FDM baskı ayarları

Her satırdan bir dosya biçimi seçin. PrusaSlicer için 3MF dosyasını açın ve nesne ayarlarını tablodan kontrol edin. STL kullanıyorsanız ayarları elle girin. Adetler ve montaj sırası için [README](README.md) dosyasına bakın.

Deneme profili PrusaSlicer 2.9.8, 0,4 mm uç, ilk katman dahil 0,12 mm katman, %100 ölçek, 3 duvar, 5 alt ve üst katman, %15 dolgu. Her dosya 180 × 180 × 180 mm hacimde ayrı dilimlendi. Destek açık olanlarda eşik 35°, üst temas mesafesi 0,2 mm. Kenarlık değerleri mm cinsindendir.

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

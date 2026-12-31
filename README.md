[English](#english) · [Türkçe](#turkce)

![3/4 görünüm](render_34.png)

![montaj kesitleri](render_montaj.png)

![parçalar](render_parcalar.png)

| ![ön yakın plan](render_detay_on.png) | ![arka yakın plan](render_detay_arka.png) |
|---|---|

![stand](render_stand.png)

<a id="english"></a>

# HİSAR A+ autonomous launcher vehicle: 1:72 3D-printable model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

> **Warning:** This is an unofficial hobby model. It is not connected with SSB, ASELSAN, ROKETSAN, FNSS, the Turkish Armed Forces or any other organisation.
> Dimensions and details were taken from public pages and photos; do not use it as a technical reference.

A static model of the tracked HİSAR A+ autonomous launcher vehicle, showing the exterior only. The launch boxes are upright in firing position.

## Source for it being in service

[AA, 10 July 2021: HİSAR A+ delivered with all its elements](https://www.aa.com.tr/tr/bilim-teknoloji/ssb-baskani-demir-hisar-a-tum-unsurlariyla-teslim-edildi-hisar-o-seri-uretime-gecme-asamasina-geldi/2300221).

## Size (1:72)

Length, width and hull height are from a secondary source ([Army Recognition](https://armyrecognition.com/military-products/army/air-defense-systems/air-defense-vehicles/hisar-a-short-range-surface-to-air-defense-missile-system-data)); the rest was scaled from 2021 photos.
The mast height was taken so that roof to radar top is twice roof to box top (Star delivery photo).

| | Real (approximate) | Model |
|---|---|---|
| Length | 7.0 m | 97.2 mm (102 with rear boxes and headlights) |
| Width (including launch boxes) | 3.9 m | 54 mm |
| Hull roof | 2.2 m | 30.6 mm |
| Launch box length | 4.3 m (0.62 of hull length) | 60.2 mm |
| Top of launch boxes | 5.3 m | 74 mm |
| Top of radar (mast raised) | 8.5 m | 117.4 mm |
| Road wheel diameter | 0.71 m | 9.8 mm |

Stand 114 x 66 mm.

## Parts

| STL | Part | Print orientation |
|---|---|---|
| `1_alt_govde` | lower hull between the tracks | underside on the bed |
| `2_palet_sol` | left track, 6 road wheels, drive sprocket, idler | outer face on the bed, pins up |
| `3_palet_sag` | right track | same |
| `4_ust_govde` | upper hull, front equipment, antennas | underside on the bed |
| `5_kutu_sol` | two left launch boxes and lift arm | outer face on the bed, lying down |
| `6_kutu_sag` | two right launch boxes | same |
| `7_direk` | radar mast and electro-optical head | upright, base on the bed |
| `8_radar` | rotating radar | upside down, top of the panel on the bed |
| `9_stand` | stand | underside on the bed |

This vehicle has no rotating turret. The rotating part of the model is the radar: it sits on the mast with a round pin and turns freely through 360 degrees.

## Printing

0.4 mm nozzle, 0.12 mm layers, 3 walls, 15% infill, supports on only for `2_palet_sol`, `3_palet_sag`, off for all other parts ([BASKI.md](BASKI.md)). Sliced in OrcaSlicer with the A1 mini and Ender-3 V3 SE profiles with no errors and no "floating" warnings.
On the track parts the hull behind the wheels prints as short bridges. Antennas are 1.2 mm in diameter; take care when removing.
`7_direk` (55 mm) and `8_radar` (36 mm) are tall with a narrow base; add a brim.
`renksiz_STL` is for single-colour printing; the colour files are in `renkli_OBJ` and `renkli_GLB`.

## Joints

Fixed joints have 0.13 mm clearance on each side, the radar pin 0.2 mm. Mouths are chamfered.

| Joint | Pin | Insertion |
|---|---|---|
| Tracks, to lower hull from the side | D at the back, rectangle at the front | 4.5 mm |
| Upper hull, to lower hull from above | D at the back, rectangle at the front | 4.5 mm |
| Launch boxes, to upper hull from the side | D and rectangle, in reverse order on left and right | 4.5 mm |
| Mast, to upper hull from above | square with clipped corner | 4.5 mm |
| Radar, to mast from above | round (rotates) | 4.6 mm |

The wall under the track sockets is about 1 mm; do not force the pin.

## Assembly order

1. Fit the tracks to the lower hull from the side. The D pin goes at the back.
2. Seat the upper hull on the pins of the lower hull.
3. Fit the launch boxes from the sides. Left and right cannot be swapped.
4. Fit the mast at the back and the radar on top of the mast.
5. Seat the model on the stand; the tracks go into their recesses.

**Gluing.** Apply glue to the pins of the tracks, upper hull, launch boxes and mast. Do not glue the radar; it stays free to turn. Do not glue the model to the stand either.

## Uncertainties

- The dimensions are not official. Box, mast and radar sizes are photo proportions.
- Mast length comes out differently from photo to photo: the same ratio is 1.6 in the DefenceTurk side photo by raw measurement, about 1.8 with perspective correction; 2.0 in the Star photo.
- Rear face: only one photo of the delivered vehicle, with the ramp open, was seen. The shape of the closed ramp, door, hinges and rear boxes is approximate.
- The roof layout was estimated from angled photos; there is no top-down photo.
- Equipment at the front corners is simplified. No weapon is visible on the remote station in delivery photos, so no barrel was added.
- Some of the vehicles are plain green, some camouflaged. The model has three-colour camouflage in green, brown and black; the hull and launch boxes are patched, the mast, radar and track units are plain. Patch positions are by eye from photos. The camouflage exists only in the colour files; a `renksiz_STL` print is painted by hand.
- The connections and lift arms on the inner faces of the boxes are simplified.
- Deliberately left out: company and product logos, lettering, flag, cables and hoses.

## Files and regenerating

`hisar_a.py` (manifold3d, numpy, fontTools; Arial Bold from Windows for lettering) produces the STLs; `hisar_a_blender.py` produces the colour models, the `hisar_a.blend` file and the renders. `ortak.py` holds the joint, lettering, stand and export helpers.

```
python hisar_a.py
blender --background --factory-startup --python hisar_a_blender.py -- .
```

## Photo sources

Used for reference only, not in the folder.

- [Akşam, 7 May 2021 delivery gallery](https://cdnarchive.aksam.com.tr/fotogaleri/galeri/2021/05/07/0705202116203859637e997d02.jpg)
- [Star, 2021 delivery (side view)](https://imgscdn.stargazete.com/imgsdisk/2021/05/07/24465517.jpg)
- [Sabah, 7 May 2021 (front low 3/4)](https://isbh.tmgrup.com.tr/sb/album/2021/05/07/1620385857104.jpg)
- [DefenceTurk (right side in the field)](https://www.defenceturk.net/wp-content/uploads/2024/06/hisar-1.jpg)
- [Army Recognition, July 2021 delivery news (front 3/4)](https://www.armyrecognition.com/archives/archives-land-defense/2021/hisar-a-air-defense-missile-system-has-been-delivered-to-turkish-army)
- [Merhaba Haber, Konya, October 2021 (rear)](https://d.merhabahaber.com/other/2021/10/08/hisar-ahava-savunma-sistemi-konyada-sergilendi-5638-dhaphoto1-001.jpg)
- [M5 Dergi infographic](https://m5dergi.com/wp-content/uploads/2021/07/98-1.jpg)

## License

Code is MIT (`LICENSE`), models and images are CC BY 4.0 (`LICENSE-MODELS`).

---

<a id="turkce"></a>

# HİSAR A+ otonom fırlatma aracı: 1:72 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> **Uyarı:** Resmi olmayan bir hobi maketidir. SSB, ASELSAN, ROKETSAN, FNSS, Türk Silahlı Kuvvetleri veya başka bir kurumla bağlantısı yoktur.
> Ölçüler ve ayrıntılar kamuya açık sayfa ve fotoğraflardan çıkarılmıştır; teknik referans olarak kullanılmamalıdır.

Paletli HİSAR A+ otonom fırlatma aracının durağan, yalnız dış görünüşü gösteren maketi. Fırlatma kutuları atış konumunda diktir.

## Hizmette olduğunun kaynağı

[AA, 10 Temmuz 2021: HİSAR A+ tüm unsurlarıyla teslim edildi](https://www.aa.com.tr/tr/bilim-teknoloji/ssb-baskani-demir-hisar-a-tum-unsurlariyla-teslim-edildi-hisar-o-seri-uretime-gecme-asamasina-geldi/2300221).

## Ölçüler (1:72)

Boy, en ve gövde yüksekliği ikincil kaynaktandır ([Army Recognition](https://armyrecognition.com/military-products/army/air-defense-systems/air-defense-vehicles/hisar-a-short-range-surface-to-air-defense-missile-system-data)); kalanı 2021 fotoğraflarından oranlanmıştır.
Direk yüksekliği, tavandan radar tepesi tavandan kutu tepesinin iki katı olacak şekilde alındı (Star teslimat fotoğrafı).

| | Gerçek (yaklaşık) | Maket |
|---|---|---|
| Boy | 7,0 m | 97,2 mm (arka kutular ve ön farlarla 102) |
| En (fırlatma kutuları dahil) | 3,9 m | 54 mm |
| Gövde tavanı | 2,2 m | 30,6 mm |
| Fırlatma kutusu boyu | 4,3 m (gövde boyunun 0,62'si) | 60,2 mm |
| Fırlatma kutularının üstü | 5,3 m | 74 mm |
| Radarın üstü (direk açık) | 8,5 m | 117,4 mm |
| Yol tekeri çapı | 0,71 m | 9,8 mm |

Stand 114 x 66 mm.

## Parçalar

| STL | Parça | Baskı yönü |
|---|---|---|
| `1_alt_govde` | paletler arasındaki alt tekne | alt yüzü tablada |
| `2_palet_sol` | sol palet, 6 yol tekeri, cer dişlisi, avara | dış yüzü tablada, pimler yukarı |
| `3_palet_sag` | sağ palet | aynı |
| `4_ust_govde` | üst gövde, ön donanım, antenler | alt yüzü tablada |
| `5_kutu_sol` | sol iki fırlatma kutusu ve kaldırma kolu | dış yüzü tablada, yatık |
| `6_kutu_sag` | sağ iki fırlatma kutusu | aynı |
| `7_direk` | radar direği ve elektro-optik başlık | dik, tabanı tablada |
| `8_radar` | dönen radar | baş aşağı, panelin üstü tablada |
| `9_stand` | stand | alt yüzü tablada |

Bu araçta döner kule yoktur. Maketin dönen kısmı radardır: yuvarlak pimle direğe oturur ve 360 derece serbest döner.

## Baskı

0,4 mm uç, 0,12 mm katman, 3 duvar, %15 dolgu, destek yalnız `2_palet_sol`, `3_palet_sag` için açık, diğer parçalarda kapalı ([BASKI.md](BASKI.md)). OrcaSlicer ile A1 mini ve Ender-3 V3 SE profillerinde hata ve "floating" uyarısı olmadan dilimlendi.
Palet parçalarında tekerlerin arkasındaki gövde kısa köprülerle basılır. Antenler 1,2 mm çapındadır, sökerken dikkat edin.
`7_direk` (55 mm) ve `8_radar` (36 mm) uzun ve dar tabanlıdır, kenarlık (brim) ekleyin.
`renksiz_STL` tek renk baskı içindir, renkli dosyalar `renkli_OBJ` ve `renkli_GLB` içindedir.

## Geçmeler

Sabit geçmelerde her yanda 0,13 mm, radar piminde 0,2 mm boşluk vardır. Ağızlar pahlıdır.

| Birleşme | Pim | Giriş |
|---|---|---|
| Paletler, alt tekneye yandan | arkada D, önde dikdörtgen | 4,5 mm |
| Üst gövde, alt tekneye üstten | arkada D, önde dikdörtgen | 4,5 mm |
| Fırlatma kutuları, üst gövdeye yandan | D ve dikdörtgen, solda ve sağda ters sırada | 4,5 mm |
| Direk, üst gövdeye üstten | kırık köşeli kare | 4,5 mm |
| Radar, direğe üstten | yuvarlak (döner) | 4,6 mm |

Palet yuvalarının altında cidar yaklaşık 1 mm'dir, pimi zorlamayın.

## Montaj sırası

1. Paletleri alt tekneye yandan takın. D pim arkada kalır.
2. Üst gövdeyi alt teknenin pimlerine oturtun.
3. Fırlatma kutularını yanlardan takın. Sol ve sağ birbirinin yerine girmez.
4. Direği arkaya, radarı direğin üstüne takın.
5. Maketi standa oturtun; paletler yuvalarına girer.

**Yapıştırma.** Paletlerin, üst gövdenin, fırlatma kutularının ve direğin pimlerine yapıştırıcı sürün. Radarı yapıştırmayın, dönsün diye serbest kalır. Maketi de standa yapıştırmayın.

## Emin olunmayanlar

- Ölçüler resmi değildir. Kutu, direk ve radar boyutları fotoğraf oranıdır.
- Direk boyu fotoğraftan fotoğrafa farklı çıkıyor: aynı oran DefenceTurk yan fotoğrafında ham ölçüyle 1,6, perspektif düzeltmesiyle yaklaşık 1,8; Star fotoğrafında 2,0.
- Arka yüz: teslim edilen aracın yalnız rampası açık bir fotoğrafı görüldü. Kapalı rampa, kapı, menteşe ve arka kutuların biçimi yaklaşıktır.
- Tavan yerleşimi eğik açılı fotoğraflardan tahmin edildi, üstten fotoğraf yoktur.
- Ön köşelerdeki donanım sadeleştirildi. Teslimat fotoğraflarında uzaktan kumandalı istasyonda silah görülmediği için namlu konmadı.
- Araçların bir kısmı düz yeşil, bir kısmı kamuflajlıdır. Maket yeşil, kahverengi ve siyah üç renk kamuflajlıdır; gövde ve fırlatma kutuları lekeli, direk, radar ve palet takımı düzdür. Leke yerleri fotoğraflardan göz kararıdır. Kamuflaj yalnız renkli dosyalarda vardır, `renksiz_STL` baskısında elle boyanır.
- Kutuların iç yüzündeki bağlantı ve kaldırma kolları basitleştirilmiştir.
- Bilerek konmayanlar: firma ve ürün logoları, yazılar, bayrak, kablolar ve hortumlar.

## Dosyalar ve yeniden üretme

`hisar_a.py` (manifold3d, numpy, fontTools; yazı için Windows'taki Arial Bold) STL'leri, `hisar_a_blender.py` renkli modelleri, `hisar_a.blend` dosyasını ve renderları üretir. `ortak.py` geçme, yazı, stand ve dışa aktarma yardımcılarıdır.

```
python hisar_a.py
blender --background --factory-startup --python hisar_a_blender.py -- .
```

## Fotoğraf kaynakları

Yalnız bakmak için kullanıldı, klasörde yoktur.

- [Akşam, 7 Mayıs 2021 teslimat galerisi](https://cdnarchive.aksam.com.tr/fotogaleri/galeri/2021/05/07/0705202116203859637e997d02.jpg)
- [Star, 2021 teslimat (yan görünüş)](https://imgscdn.stargazete.com/imgsdisk/2021/05/07/24465517.jpg)
- [Sabah, 7 Mayıs 2021 (ön alt 3/4)](https://isbh.tmgrup.com.tr/sb/album/2021/05/07/1620385857104.jpg)
- [DefenceTurk (arazide sağ yan)](https://www.defenceturk.net/wp-content/uploads/2024/06/hisar-1.jpg)
- [Army Recognition, Temmuz 2021 teslim haberi (ön 3/4)](https://www.armyrecognition.com/archives/archives-land-defense/2021/hisar-a-air-defense-missile-system-has-been-delivered-to-turkish-army)
- [Merhaba Haber, Konya, Ekim 2021 (arka)](https://d.merhabahaber.com/other/2021/10/08/hisar-ahava-savunma-sistemi-konyada-sergilendi-5638-dhaphoto1-001.jpg)
- [M5 Dergi bilgi grafiği](https://m5dergi.com/wp-content/uploads/2021/07/98-1.jpg)

## Lisans

Kod MIT (`LICENSE`), modeller ve görseller CC BY 4.0 (`LICENSE-MODELS`).

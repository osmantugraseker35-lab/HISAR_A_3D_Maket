# HİSAR A+ otonom fırlatma aracı: 1:72 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> **Uyarı:** Resmi olmayan bir hobi maketidir. SSB, ASELSAN, ROKETSAN, FNSS, Türk Silahlı Kuvvetleri veya başka bir kurumla bağlantısı yoktur.
> Ölçüler ve ayrıntılar kamuya açık sayfa ve fotoğraflardan çıkarılmıştır; teknik referans olarak kullanılmamalıdır.

Paletli HİSAR A+ otonom fırlatma aracının durağan, yalnız dış görünüşü gösteren maketi. Fırlatma kutuları atış konumunda diktir.

![3/4 görünüm](render_34.png)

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

0,4 mm uç, 0,12 mm katman, 3 duvar, %15 dolgu, destek yok. OrcaSlicer ile A1 mini ve Ender-3 V3 SE profillerinde hata ve "floating" uyarısı olmadan dilimlendi.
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

![montaj kesitleri](render_montaj.png)

## Montaj sırası

1. Paletleri alt tekneye yandan takın. D pim arkada kalır.
2. Üst gövdeyi alt teknenin pimlerine oturtun.
3. Fırlatma kutularını yanlardan takın. Sol ve sağ birbirinin yerine girmez.
4. Direği arkaya, radarı direğin üstüne takın.
5. Maketi standa oturtun; paletler yuvalarına girer.

**Yapıştırma.** Paletlerin, üst gövdenin, fırlatma kutularının ve direğin pimlerine yapıştırıcı sürün. Radarı yapıştırmayın, dönsün diye serbest kalır. Maketi de standa yapıştırmayın.

![parçalar](render_parcalar.png)

| ![ön yakın plan](render_detay_on.png) | ![arka yakın plan](render_detay_arka.png) |
|---|---|

![stand](render_stand.png)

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

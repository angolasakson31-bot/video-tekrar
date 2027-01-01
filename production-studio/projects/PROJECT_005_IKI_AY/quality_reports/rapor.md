# QUALITY REPORT: PROJECT_005_IKI_AY

Genel durum: **MAJOR** (tur 0, 2027-01-01 19:05:47)

| Alan | Puan |
|---|---|
| Senaryo | 35 |
| Görsel tutarlılık | 0 |
| Kamera kalitesi | 60 |
| Ses kalitesi | 60 |
| Teknik kalite | 80 |

## Bulunan hatalar

- **MINOR** SCENE_011 `SEN_HIZ` Konuşma hızı saniyede 4.5 kelime. 
- **MINOR** SCENE_031 `SEN_HIZ` Konuşma hızı saniyede 5.1 kelime. 
- **MINOR** SCENE_041 `SEN_HIZ` Konuşma hızı saniyede 4.4 kelime. 
- **MINOR** SCENE_049 `SEN_SURE` Sahne 1.0 saniye. 
- **MINOR** SCENE_056 `SEN_HIZ` Konuşma hızı saniyede 4.6 kelime. 
- **MINOR** SCENE_058 `SEN_HIZ` Konuşma hızı saniyede 4.4 kelime. 
- **MINOR** SCENE_059 `SEN_SURE` Sahne 1.2 saniye. 
- **MAJOR** SCENE_039 `TEK_KESME` Sahne geçişi planlanan karede değil. Sahne yeniden çizilmeli.
- **MAJOR** SCENE_017 `KAM_HAREKETSIZ` path planlandı ama videoda hareket ölçülemedi. Sahne yeniden çizilmeli.
- **MAJOR** SCENE_038 `KAM_HAREKETSIZ` path planlandı ama videoda hareket ölçülemedi. Sahne yeniden çizilmeli.
- **MAJOR** SCENE_044 `SES_CUMLE` Cümle anlaşılmıyor (%75): duyulan 'kamanın bağırdı'. Bu cümle yeniden seslendirilmeli.
- **MAJOR**  `SES_TEPE` Ses tepe değeri -0.3 dBFS, kırpılma riski. 
- **MAJOR** SCENE_016 `AJAN` "Elini yakaladım" derken eller hiç değmiyor (28.85-29.49 s): Elif'in eli Abi'nin elinin üstünde boşta, yüzü de saçının arkasında. Kayma bu yüzden anlaşılmıyor. Elif'in ilk yuk değerini (3.5) ve start x değerini eller birleşecek kadar düşür/yaklaştır; "@kaydı"ya kadar temas korunmalı. Kamerayı Elif'in yüzünü görecek tarafa al.
- **MAJOR** SCENE_017 `AJAN` "Işığa doğru yükseldi" denirken Elif 30.9 s'de ayın üst kenarına çıkıyor, 31.2 s'den sonra ayın epey üstünde, boş gökte. 18. çekimde yeniden ayın önünde. characters[ELIF].yuk [8,26] son değerini ay diskinin içinde bitecek kadar düşür (deneme: 15).
- **MAJOR** SCENE_024 `AJAN` Ağız kapanınca (43.8-44.37 s) kırmızı ağız içi çenenin altından taşıyor, dil çeneyi deliyor. agiz 0.25 altına inince PROP_041 ağız içi ve dilini gizle/küçült; ya da agiz sonunu 0.12 yap ve kamerayı çene altını görmeyecek kadar yükselt.
- **MAJOR** SCENE_029 `AJAN` "Herkes ışığını söndürdü" derken yalnız üst kat pencereleri kararıyor; iki sokak lambası ve alt pencereler yanık, meydan aynı parlaklıkta. 32 ve 35. çekimlerde pencereler yine yanık. @söndürdü anında lambaları ve alt pencereleri de söndür, ortam ışığını düşür (atmosphere ay_kara). 32 ve 35'te de pencereleri kapalı tut.
- **MAJOR** SCENE_042 `AJAN` 73.5-74.17 s: alt çene tepelerin içinde kalıyor, alt dişler tepelerin önünde havada asılı duruyor. Yüz göz anının sonunu bozuyor. PROP_041 pos y değerini 60'tan yukarı al (deneme: 80) ya da z'yi tepelerin önüne çek; son agiz 0.45 yerine 0.3.
- **MAJOR** SCENE_048 `AJAN` Olta ısırılmıyor: 84.28 s'de ay üst dudağın ve gözün içinden geçiyor, 84.5 s'de dişlerin ardında neredeyse görünmüyor, ağız sonra boş gibi kapanıyor. Çekim aysız başlıyor. yut yolunu dudağın önünden dolaştır; ay açık ağızda dişlerin arasında en az 0.25 s görünsün, sonra agiz 0 olsun. Açılış look noktasını ayı alacak şekilde sola kaydır.
- **MAJOR** SCENE_050 `AJAN` 87.9 s'den sonra altın gökyüzü ağzın içindeki deliklerden ve gövdeden görünüyor; canavar cam gibi saydam. 51'de (90.5 s sonrası) neredeyse tümüyle saydamlaşıyor. karin artarken gövde ve ağız içi malzemesini opak tut, deliklerin arkasına koyu iç yüzey koy. 51'de saydamlaşma yerine canavarı tepelerin arkasına düşür.
- **MAJOR** SCENE_060 `AJAN` Kapanış uyarısındaki "sus" hareketi görünmüyor: kamera sağa kayınca susturan el sol kenarda kesiliyor (108.2 s'den sona), Abi köşede kalıyor. camera.keys 2. ve 3. look x değerlerini (-.1, -.2) artır (+x ekranda sol; deneme: .9) ya da Abi start x .95 yerine .3.
- **MINOR** SCENE_014 `AJAN` İlk yarıda (26.2-26.8 s) Elif'in başı gövdesine gömülü, ağzı kazağın arkasında kesik. bakyuk öncesi baş eğimini azalt ya da hareketi at=-1 ile yukarı bakışa yakın başlat.
- **MINOR** SCENE_036 `AJAN` "Yan yana dizdik" derken kimse fenere dokunmuyor; dört kişi sırtı dönük, fenerler arkalarında dağınık. En az bir karaktere elde fener ver ve yere koydur; öndeki fenerleri düzgün sıra yap.
- **MINOR** SCENE_049 `AJAN` Canavar ters dönmüş ve yüzü kadrajda yok; çatlayan şeyin karnı olduğu ilk bakışta zor okunuyor. rot [-18,136,34] değerini en az bir büyük göz görünecek kadar çevir ya da kamerayı geri al.
- **MINOR** SCENE_057 `AJAN` "Kırptı" sözü 103.33 s'de bitiyor, göz ancak yaklaşık 103.6 s'de kapanıyor. Yarı açık karede kapalı göz çizgileri gözün üstünde kalıyor (103.48 s). Göz kapanma anahtarlarını .62/.74'ten "@kırptı" sözüne bağla; goz>0 iken cizgi=0.

Yeniden render edilecek sahneler: SCENE_016, SCENE_017, SCENE_024, SCENE_029, SCENE_038, SCENE_039, SCENE_042, SCENE_044, SCENE_048, SCENE_050, SCENE_060

## Ölçümler

```json
{
 "bilincli_tercih": [
  "SCENE_001 KAM_KADRAJ: Özne gökteki iki ay",
  "SCENE_005 KAM_KADRAJ: Özne sahte ay, çocuk alt kenarda ölçek için",
  "SCENE_006 KAM_ENGEL: Kalabalık önünden kayma",
  "SCENE_006 KAM_KADRAJ: Yüzünü kapatan kalabalık, tek özne yok",
  "SCENE_007 KAM_KADRAJ: Özne yerden kesilen ayaklar",
  "SCENE_008 KAM_KADRAJ: Özne boş gökyüzü, kamera yukarı kalkıyor",
  "SCENE_015 KAM_KADRAJ: Özne yerden kesilen ayaklar",
  "SCENE_022 KAM_KADRAJ: Özne canavar, çocuk ölçek için",
  "SCENE_023 KAM_ONNESNE: Evler dişlerle boy karşılaştırması için önde",
  "SCENE_037 KAM_ENGEL: Kalabalığın arkasından yükselen kamera",
  "SCENE_043 KAM_KADRAJ: Özne dalan canavar, önde kaçanlar",
  "SCENE_051 KAM_KADRAJ: Özne fışkıran yıldızlar",
  "SCENE_051 GOR_NESNE PROP_042: Binlerce küçük yıldız; önizlemede gözle görüldü",
  "SCENE_053 KAM_KADRAJ: Özne gökten inen Elif",
  "SCENE_059 KAM_KADRAJ: Özne gökyüzü"
 ],
 "teknik": {
  "boyut": [
   1080,
   1920
  ],
  "fps": "30/1",
  "kare": 3329,
  "beklenen_kare": 3329,
  "sure": 110.967,
  "kodek": [
   "h264",
   "aac"
  ]
 },
 "renk": {
  "SCENE_001": {
   "ornek": 8,
   "uyum": 1.0
  },
  "SCENE_002": {
   "ornek": 201,
   "uyum": 0.95
  },
  "SCENE_003": {
   "ornek": 79,
   "uyum": 0.87
  },
  "SCENE_004": {
   "ornek": 134,
   "uyum": 0.98
  },
  "SCENE_005": {
   "ornek": 30,
   "uyum": 0.77
  },
  "SCENE_006": {
   "ornek": 342,
   "uyum": 0.94
  },
  "SCENE_007": {
   "ornek": 311,
   "uyum": 0.95
  },
  "SCENE_008": {
   "ornek": 40,
   "uyum": 0.93
  },
  "SCENE_009": {
   "ornek": 301,
   "uyum": 0.96
  },
  "SCENE_010": {
   "ornek": 323,
   "uyum": 0.96
  },
  "SCENE_011": {
   "ornek": 238,
   "uyum": 0.96
  },
  "SCENE_012": {
   "ornek": 137,
   "uyum": 0.88
  },
  "SCENE_013": {
   "ornek": 265,
   "uyum": 0.89
  },
  "SCENE_014": {
   "ornek": 535,
   "uyum": 0.92
  },
  "SCENE_015": {
   "ornek": 352,
   "uyum": 0.94
  },
  "SCENE_016": {
   "ornek": 180,
   "uyum": 0.91
  },
  "SCENE_017": {
   "ornek": 89,
   "uyum": 0.84
  },
  "SCENE_018": {
   "ornek": 2,
   "uyum": 0.5
  },
  "SCENE_019": {
   "ornek": 337,
   "uyum": 0.97
  },
  "SCENE_020": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_021": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_022": {
   "ornek": 70,
   "uyum": 0.93
  },
  "SCENE_023": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_024": {
   "ornek": 2,
   "uyum": 1.0
  },
  "SCENE_025": {
   "ornek": 89,
   "uyum": 0.9
  },
  "SCENE_026": {
   "ornek": 92,
   "uyum": 0.96
  },
  "SCENE_027": {
   "ornek": 176,
   "uyum": 0.93
  },
  "SCENE_028": {
   "ornek": 121,
   "uyum": 0.95
  },
  "SCENE_029": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_030": {
   "ornek": 357,
   "uyum": 0.8
  },
  "SCENE_031": {
   "ornek": 160,
   "uyum": 0.86
  },
  "SCENE_032": {
   "ornek": 10,
   "uyum": 0.9
  },
  "SCENE_033": {
   "ornek": 154,
   "uyum": 0.95
  },
  "SCENE_034": {
   "ornek": 193,
   "uyum": 0.89
  },
  "SCENE_035": {
   "ornek": 224,
   "uyum": 0.83
  },
  "SCENE_036": {
   "ornek": 164,
   "uyum": 0.9
  },
  "SCENE_037": {
   "ornek": 11,
   "uyum": 0.82
  },
  "SCENE_038": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_039": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_040": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_041": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_042": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_043": {
   "ornek": 75,
   "uyum": 0.69
  },
  "SCENE_044": {
   "ornek": 508,
   "uyum": 0.86
  },
  "SCENE_045": {
   "ornek": 518,
   "uyum": 0.96
  },
  "SCENE_046": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_047": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_048": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_049": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_050": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_051": {
   "ornek": 26,
   "uyum": 0.65
  },
  "SCENE_052": {
   "ornek": 138,
   "uyum": 0.85
  },
  "SCENE_053": {
   "ornek": 133,
   "uyum": 0.91
  },
  "SCENE_054": {
   "ornek": 238,
   "uyum": 0.91
  },
  "SCENE_055": {
   "ornek": 446,
   "uyum": 0.95
  },
  "SCENE_056": {
   "ornek": 567,
   "uyum": 1.0
  },
  "SCENE_057": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_058": {
   "ornek": 348,
   "uyum": 0.89
  },
  "SCENE_059": {
   "ornek": 28,
   "uyum": 1.0
  },
  "SCENE_060": {
   "ornek": 136,
   "uyum": 0.97
  }
 },
 "kamera": {
  "SCENE_001": {
   "hareket": "path",
   "olcek_degisimi": 0.71,
   "kayma": 0.29,
   "olcum": 14
  },
  "SCENE_002": {
   "hareket": "path",
   "olcek_degisimi": 1.14,
   "kayma": 0.13,
   "olcum": 11
  },
  "SCENE_003": {
   "hareket": "path",
   "olcek_degisimi": 1.0,
   "kayma": 0.11,
   "olcum": 11
  },
  "SCENE_004": {
   "hareket": "path",
   "olcek_degisimi": 1.04,
   "kayma": 0.15,
   "olcum": 15
  },
  "SCENE_005": {
   "hareket": "path",
   "olcek_degisimi": 1.32,
   "kayma": 0.06,
   "olcum": 13
  },
  "SCENE_006": {
   "hareket": "path",
   "olcek_degisimi": 0.93,
   "kayma": 0.34,
   "olcum": 7
  },
  "SCENE_007": {
   "hareket": "path",
   "olcek_degisimi": 0.86,
   "kayma": 0.51,
   "olcum": 9
  },
  "SCENE_008": {
   "hareket": "path",
   "olcek_degisimi": 0.75,
   "kayma": 0.42,
   "olcum": 12
  },
  "SCENE_009": {
   "hareket": "path",
   "olcek_degisimi": 1.22,
   "kayma": 0.15,
   "olcum": 12
  },
  "SCENE_010": {
   "hareket": "path",
   "olcek_degisimi": 1.25,
   "kayma": 0.09,
   "olcum": 8
  },
  "SCENE_011": {
   "hareket": "path",
   "olcek_degisimi": 1.36,
   "kayma": 0.29,
   "olcum": 12
  },
  "SCENE_012": {
   "hareket": "path",
   "olcek_degisimi": 1.12,
   "kayma": 0.13,
   "olcum": 12
  },
  "SCENE_013": {
   "hareket": "path",
   "olcek_degisimi": 1.08,
   "kayma": 0.26,
   "olcum": 13
  },
  "SCENE_014": {
   "hareket": "path",
   "olcek_degisimi": 0.98,
   "kayma": 0.25,
   "olcum": 6
  },
  "SCENE_015": {
   "hareket": "path",
   "olcek_degisimi": 1.17,
   "kayma": 0.58,
   "olcum": 12
  },
  "SCENE_016": {
   "hareket": "path",
   "olcek_degisimi": 0.95,
   "kayma": 0.59,
   "olcum": 15
  },
  "SCENE_017": {
   "hareket": "path",
   "olcek_degisimi": 1.01,
   "kayma": 0.04,
   "olcum": 11
  },
  "SCENE_018": {
   "hareket": "path",
   "olcek_degisimi": 1.0,
   "kayma": 0.08,
   "olcum": 12
  },
  "SCENE_019": {
   "hareket": "path",
   "olcek_degisimi": 1.02,
   "kayma": 0.01,
   "olcum": 1,
   "not": "arka plan yetersiz, videodan ölçülemedi; geometriden doğrulandı"
  },
  "SCENE_020": {
   "hareket": "path",
   "olcek_degisimi": 1.08,
   "kayma": 0.3,
   "olcum": 13
  },
  "SCENE_021": {
   "hareket": "path",
   "olcek_degisimi": 0.52,
   "kayma": 1.04,
   "olcum": 14
  },
  "SCENE_022": {
   "hareket": "path",
   "olcek_degisimi": 0.86,
   "kayma": 0.09,
   "olcum": 13
  },
  "SCENE_023": {
   "hareket": "path",
   "olcek_degisimi": 1.01,
   "kayma": 0.21,
   "olcum": 12
  },
  "SCENE_024": {
   "hareket": "path",
   "olcek_degisimi": 1.1,
   "kayma": 0.37,
   "olcum": 13
  },
  "SCENE_025": {
   "hareket": "path",
   "olcek_degisimi": 0.73,
   "kayma": 0.2,
   "olcum": 12
  },
  "SCENE_026": {
   "hareket": "path",
   "olcek_degisimi": 1.01,
   "kayma": 0.2,
   "olcum": 13
  },
  "SCENE_027": {
   "hareket": "path",
   "olcek_degisimi": 1.01,
   "kayma": 0.01,
   "olcum": 1,
   "not": "arka plan yetersiz, videodan ölçülemedi; geometriden doğrulandı"
  },
  "SCENE_028": {
   "hareket": "path",
   "olcek_degisimi": 1.0,
   "kayma": 0.16,
   "olcum": 14
  },
  "SCENE_029": {
   "hareket": "path",
   "olcek_degisimi": 1.12,
   "kayma": 0.12,
   "olcum": 14
  },
  "SCENE_030": {
   "hareket": "path",
   "olcek_degisimi": 1.74,
   "kayma": 0.12,
   "olcum": 10
  },
  "SCENE_031": {
   "hareket": "path",
   "olcek_degisimi": 0.98,
   "kayma": 0.06,
   "olcum": 11
  },
  "SCENE_032": {
   "hareket": "path",
   "olcek_degisimi": 1.09,
   "kayma": 0.15,
   "olcum": 13
  },
  "SCENE_033": {
   "hareket": "path",
   "olcek_degisimi": 1.35,
   "kayma": 0.25,
   "olcum": 14
  },
  "SCENE_034": {
   "hareket": "path",
   "olcek_degisimi": 1.8,
   "kayma": 0.32,
   "olcum": 10
  },
  "SCENE_035": {
   "hareket": "path",
   "olcek_degisimi": 0.96,
   "kayma": 0.05,
   "olcum": 13
  },
  "SCENE_036": {
   "hareket": "path",
   "olcek_degisimi": 0.92,
   "kayma": 0.84,
   "olcum": 12
  },
  "SCENE_037": {
   "hareket": "path",
   "olcek_degisimi": 0.71,
   "kayma": 0.29,
   "olcum": 12
  },
  "SCENE_038": {
   "hareket": "path",
   "olcek_degisimi": 1.0,
   "kayma": 0.02,
   "olcum": 11
  },
  "SCENE_039": {
   "hareket": "path",
   "olcek_degisimi": 1.06,
   "kayma": 0.09,
   "olcum": 12
  },
  "SCENE_040": {
   "hareket": "path",
   "olcek_degisimi": 1.42,
   "kayma": 0.05,
   "olcum": 14
  },
  "SCENE_041": {
   "hareket": "path",
   "olcek_degisimi": 0.79,
   "kayma": 0.08,
   "olcum": 12
  },
  "SCENE_042": {
   "hareket": "path",
   "olcek_degisimi": 0.5,
   "kayma": 0.19,
   "olcum": 12
  },
  "SCENE_043": {
   "hareket": "path",
   "olcek_degisimi": 1.6,
   "kayma": 0.12,
   "olcum": 14
  },
  "SCENE_044": {
   "hareket": "path",
   "olcek_degisimi": 1.06,
   "kayma": 0.02,
   "olcum": 3,
   "not": "arka plan yetersiz, videodan ölçülemedi; geometriden doğrulandı"
  },
  "SCENE_045": {
   "hareket": "path",
   "olcek_degisimi": 1.0,
   "kayma": 0.0,
   "olcum": 0,
   "not": "arka plan yetersiz, videodan ölçülemedi; geometriden doğrulandı"
  },
  "SCENE_046": {
   "hareket": "path",
   "olcek_degisimi": 1.04,
   "kayma": 0.03,
   "olcum": 13
  },
  "SCENE_047": {
   "hareket": "path",
   "olcek_degisimi": 0.86,
   "kayma": 0.31,
   "olcum": 13
  },
  "SCENE_048": {
   "hareket": "path",
   "olcek_degisimi": 1.72,
   "kayma": 0.51,
   "olcum": 14
  },
  "SCENE_049": {
   "hareket": "path",
   "olcek_degisimi": 1.17,
   "kayma": 0.06,
   "olcum": 9
  },
  "SCENE_050": {
   "hareket": "path",
   "olcek_degisimi": 0.69,
   "kayma": 0.08,
   "olcum": 13
  },
  "SCENE_051": {
   "hareket": "path",
   "olcek_degisimi": 0.5,
   "kayma": 0.17,
   "olcum": 13
  },
  "SCENE_052": {
   "hareket": "path",
   "olcek_degisimi": 0.92,
   "kayma": 0.37,
   "olcum": 13
  },
  "SCENE_053": {
   "hareket": "path",
   "olcek_degisimi": 1.39,
   "kayma": 0.71,
   "olcum": 13
  },
  "SCENE_054": {
   "hareket": "path",
   "olcek_degisimi": 0.73,
   "kayma": 0.15,
   "olcum": 14
  },
  "SCENE_055": {
   "hareket": "path",
   "olcek_degisimi": 1.05,
   "kayma": 0.42,
   "olcum": 13
  },
  "SCENE_056": {
   "hareket": "path",
   "olcek_degisimi": 1.0,
   "kayma": 0.0,
   "olcum": 0,
   "not": "arka plan yetersiz, videodan ölçülemedi; geometriden doğrulandı"
  },
  "SCENE_057": {
   "hareket": "path",
   "olcek_degisimi": 1.38,
   "kayma": 0.1,
   "olcum": 14
  },
  "SCENE_058": {
   "hareket": "path",
   "olcek_degisimi": 1.09,
   "kayma": 0.08,
   "olcum": 5
  },
  "SCENE_059": {
   "hareket": "path",
   "olcek_degisimi": 1.17,
   "kayma": 0.14,
   "olcum": 11
  },
  "SCENE_060": {
   "hareket": "path",
   "olcek_degisimi": 0.91,
   "kayma": 0.3,
   "olcum": 12
  }
 },
 "ses": {
  "lufs": -14.2,
  "tepe": -0.3,
  "benzerlik": 0.99,
  "duyulan": "bu kasabada gökyüzünde iki ay var biri gerçek diğeri bizi yiyor gerçek ay hiç konuşmaz ama sahte ay senin adını bilir adını duyarsan sakın yukarı bakma bakarsan ayakların yerden kesilir bizim gökyüzümüzde tek bir yıldız bile yok babaannem eskiden binlercesi vardı der nereye gittiklerini sorunca perdeyi kapatır dün gece kardeşim elif bir ses duydu elif ben annen yukarı bak ama annem yanında oturuyordu elif yukarı baktı ayakları yerden kesildi elini yakaladım kaydı ışığına doğru yükseldi ve ışığın arkasında bir ağız açıldı o zaman gördüm o bir ay değildi bir oltaydı arkasında dağlardan büyük bir canavar vardı dişleri evlerimizden uzundu ağzını kapattı ve gökyüzü sustu sonra ses benim adımı söyledi hem de elif in sesiyle abi yukarı bak herkes ışığını söndürdü ben yaktım çünkü bir şey fark ettim o bizi ışıkla avlıyordu demek ki o da ışığa aç kapı kapı koştum  bin fener topladık hepsini yan yana dizdik ve yerde kocaman bir ay yaptık kanavar durdu yavaşça bize döndü karanlıkta bir göz açıldı sonra bir tane daha sonra yüz tane üstümüze daldı kanavar bağırdı şimdi  bin fener aynı anda söndü karanlıkta tek ışık kaldı kendi oltası ne canavar onu ısırdı karnı boydan boya yarıldı içinden binlerce yıldız fışkırdı meğer yıllardır yıldızlarımızı yiyormuş ve yıldızların arasında elif süzülerek indi bu gece gökyüzünde tek bir ay var sonunda güvendeyiz ama az önce o ay göz kırptı sizin orada kaç ay var bir bakın ama adınızı söylerse sakın cevap vermeyin",
  "altyazi_kayma": 0.01,
  "en_kotu_kayma": 0.83,
  "eslesen": 229,
  "konusma_muzik_db": 15.7
 },
 "ikinci_dinleme": {
  "SCENE_025": {
   "beklenen": "ve gökyüzü sustu",
   "duyulan": "ve gökyüzü sustu",
   "oran": 1.0
  },
  "SCENE_030": {
   "beklenen": "ben yaktım",
   "duyulan": "ben yaktım",
   "oran": 1.0
  },
  "SCENE_044": {
   "beklenen": "babaannem bağırdı",
   "duyulan": "kamanın bağırdı",
   "oran": 0.75
  },
  "SCENE_057": {
   "beklenen": "o ay göz kırptı",
   "duyulan": "o ay göz kırptı",
   "oran": 1.0
  },
  "SCENE_059": {
   "beklenen": "bir bakın",
   "duyulan": "bir bakın",
   "oran": 1.0
  }
 },
 "ajan": "görüşü eklendi"
}
```
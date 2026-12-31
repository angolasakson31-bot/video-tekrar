# QUALITY REPORT: PROJECT_002_PAMUK

Genel durum: **CRITICAL** (tur 4, 2026-12-31 17:23:30)

| Alan | Puan |
|---|---|
| Senaryo | 95 |
| Görsel tutarlılık | 10 |
| Kamera kalitesi | 100 |
| Ses kalitesi | 80 |
| Teknik kalite | 100 |

## Bulunan hatalar

- **MINOR** SCENE_009 `SEN_SURE` Sahne 1.0 saniye. 
- **CRITICAL** SCENE_021 `GOR_RENK` Videodaki karakter renkleri kütüphanedeki modelle %45 uyuşuyor. Doğru karakterle yeniden çizilmeli.
- **CRITICAL** SCENE_024 `GOR_RENK` Videodaki karakter renkleri kütüphanedeki modelle %46 uyuşuyor. Doğru karakterle yeniden çizilmeli.
- **MAJOR** SCENE_027 `SES_CUMLE` Cümle anlaşılmıyor (%64): duyulan 'çünkü denizden biri ona mi yavladı altyazı m k altyazı m k altyazı m k'. Bu cümle yeniden seslendirilmeli.

Yeniden render edilecek sahneler: SCENE_021, SCENE_024, SCENE_027

## Ölçümler

```json
{
 "bilincli_tercih": [
  "SCENE_003 KAM_KADRAJ: Plan parmak uçlarındaki ayaklardan başlayıp yüze çıkar."
 ],
 "teknik": {
  "boyut": [
   1080,
   1920
  ],
  "fps": "30/1",
  "kare": 1850,
  "beklenen_kare": 1850,
  "sure": 61.667,
  "kodek": [
   "h264",
   "aac"
  ]
 },
 "renk": {
  "SCENE_001": {
   "ornek": 62,
   "uyum": 0.85
  },
  "SCENE_002": {
   "ornek": 595,
   "uyum": 0.98
  },
  "SCENE_003": {
   "ornek": 370,
   "uyum": 0.86
  },
  "SCENE_004": {
   "ornek": 72,
   "uyum": 0.97
  },
  "SCENE_005": {
   "ornek": 547,
   "uyum": 0.9
  },
  "SCENE_006": {
   "ornek": 89,
   "uyum": 0.76
  },
  "SCENE_007": {
   "ornek": 493,
   "uyum": 1.0
  },
  "SCENE_008": {
   "ornek": 423,
   "uyum": 0.98
  },
  "SCENE_009": {
   "ornek": 205,
   "uyum": 0.95
  },
  "SCENE_010": {
   "ornek": 245,
   "uyum": 0.98
  },
  "SCENE_011": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_012": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_013": {
   "ornek": 229,
   "uyum": 0.98
  },
  "SCENE_014": {
   "ornek": 60,
   "uyum": 0.93
  },
  "SCENE_015": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_016": {
   "ornek": 214,
   "uyum": 0.99
  },
  "SCENE_017": {
   "ornek": 13,
   "uyum": 0.62
  },
  "SCENE_018": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_019": {
   "ornek": 481,
   "uyum": 0.98
  },
  "SCENE_020": {
   "ornek": 214,
   "uyum": 0.94
  },
  "SCENE_021": {
   "ornek": 240,
   "uyum": 0.46
  },
  "SCENE_022": {
   "ornek": 0,
   "uyum": null
  },
  "SCENE_023": {
   "ornek": 37,
   "uyum": 0.78
  },
  "SCENE_024": {
   "ornek": 75,
   "uyum": 0.47
  },
  "SCENE_025": {
   "ornek": 190,
   "uyum": 0.91
  },
  "SCENE_026": {
   "ornek": 160,
   "uyum": 0.86
  },
  "SCENE_027": {
   "ornek": 187,
   "uyum": 0.85
  }
 },
 "kamera": {
  "SCENE_001": {
   "hareket": "path",
   "olcek_degisimi": 1.31,
   "kayma": 0.15,
   "olcum": 13
  },
  "SCENE_002": {
   "hareket": "path",
   "olcek_degisimi": 1.29,
   "kayma": 0.25,
   "olcum": 7
  },
  "SCENE_003": {
   "hareket": "path",
   "olcek_degisimi": 1.48,
   "kayma": 1.52,
   "olcum": 14
  },
  "SCENE_004": {
   "hareket": "path",
   "olcek_degisimi": 1.02,
   "kayma": 0.65,
   "olcum": 12
  },
  "SCENE_005": {
   "hareket": "path",
   "olcek_degisimi": 0.8,
   "kayma": 0.6,
   "olcum": 3,
   "not": "arka plan yetersiz, videodan ölçülemedi; geometriden doğrulandı"
  },
  "SCENE_006": {
   "hareket": "path",
   "olcek_degisimi": 1.25,
   "kayma": 0.17,
   "olcum": 11
  },
  "SCENE_007": {
   "hareket": "path",
   "olcek_degisimi": 1.15,
   "kayma": 0.06,
   "olcum": 3,
   "not": "arka plan yetersiz, videodan ölçülemedi; geometriden doğrulandı"
  },
  "SCENE_008": {
   "hareket": "path",
   "olcek_degisimi": 1.52,
   "kayma": 0.28,
   "olcum": 9
  },
  "SCENE_009": {
   "hareket": "path",
   "olcek_degisimi": 0.54,
   "kayma": 0.08,
   "olcum": 8
  },
  "SCENE_010": {
   "hareket": "path",
   "olcek_degisimi": 1.11,
   "kayma": 0.15,
   "olcum": 13
  },
  "SCENE_011": {
   "hareket": "path",
   "olcek_degisimi": 0.96,
   "kayma": 0.34,
   "olcum": 12
  },
  "SCENE_012": {
   "hareket": "path",
   "olcek_degisimi": 1.54,
   "kayma": 0.27,
   "olcum": 12
  },
  "SCENE_013": {
   "hareket": "path",
   "olcek_degisimi": 1.43,
   "kayma": 0.34,
   "olcum": 11
  },
  "SCENE_014": {
   "hareket": "path",
   "olcek_degisimi": 1.15,
   "kayma": 0.14,
   "olcum": 12
  },
  "SCENE_015": {
   "hareket": "path",
   "olcek_degisimi": 2.37,
   "kayma": 0.73,
   "olcum": 12
  },
  "SCENE_016": {
   "hareket": "path",
   "olcek_degisimi": 1.59,
   "kayma": 0.13,
   "olcum": 14
  },
  "SCENE_017": {
   "hareket": "path",
   "olcek_degisimi": 1.15,
   "kayma": 0.65,
   "olcum": 14
  },
  "SCENE_018": {
   "hareket": "path",
   "olcek_degisimi": 1.18,
   "kayma": 0.25,
   "olcum": 12
  },
  "SCENE_019": {
   "hareket": "path",
   "olcek_degisimi": 0.8,
   "kayma": 0.66,
   "olcum": 12
  },
  "SCENE_020": {
   "hareket": "path",
   "olcek_degisimi": 1.0,
   "kayma": 0.0,
   "olcum": 0,
   "not": "arka plan yetersiz, videodan ölçülemedi; geometriden doğrulandı"
  },
  "SCENE_021": {
   "hareket": "path",
   "olcek_degisimi": 1.08,
   "kayma": 0.34,
   "olcum": 11
  },
  "SCENE_022": {
   "hareket": "path",
   "olcek_degisimi": 1.16,
   "kayma": 0.02,
   "olcum": 12
  },
  "SCENE_023": {
   "hareket": "path",
   "olcek_degisimi": 1.24,
   "kayma": 0.08,
   "olcum": 15
  },
  "SCENE_024": {
   "hareket": "path",
   "olcek_degisimi": 1.21,
   "kayma": 0.13,
   "olcum": 12
  },
  "SCENE_025": {
   "hareket": "path",
   "olcek_degisimi": 0.99,
   "kayma": 0.84,
   "olcum": 12
  },
  "SCENE_026": {
   "hareket": "path",
   "olcek_degisimi": 1.18,
   "kayma": 0.1,
   "olcum": 12
  },
  "SCENE_027": {
   "hareket": "path",
   "olcek_degisimi": 1.0,
   "kayma": 0.16,
   "olcum": 11
  }
 },
 "ses": {
  "lufs": -14.2,
  "tepe": -1.2,
  "benzerlik": 0.96,
  "duyulan": "kasabamızın ortasında deva bir kedi uyuyor ve ses çıkarmak yasak herkes parmak okunda yürür aşçı tenserelerine çorap giydirir kaptan bile fısıldayarak bağırır çünkü uyanırsa hepimizi yermiş ama bir gün burnum kaşındı tuttum tuttum tutamadım hapşul herkes dondu kuşlar havalandı sonra koka bir göz açıldı herkes kaçtı ben kaçamadım burnunu bana uzattı boynunda bir küne vardı pamuk yazıyordu fısıldadım pamuk bütün kasaba titremeye başladı ama kızgın değildi mürlüyordu arkamda bir baston düştü anneannem ağlıyordu çokukken miniçik bir kedi kaybetmiş kedi hiç gitmemiş sadeke büyümüş altmış yıldır adını söylemesini beklemiş artık kasabamızda sessizlik yasak ama dün gece pamuk denize bakıp tüylerini kabardı çünkü denizden biri ona mi yavladı altyazı m k altyazı m k altyazı m k",
  "altyazi_kayma": 0.01,
  "en_kotu_kayma": 0.4,
  "eslesen": 93,
  "konusma_muzik_db": 11.0
 },
 "ajan": "henüz bakmadı"
}
```
# QUALITY REPORT: PROJECT_001_GOKYUZU

Genel durum: **PASS** (tur 0, 2026-12-31 15:13:12)

| Alan | Puan |
|---|---|
| Senaryo | 100 |
| Görsel tutarlılık | 90 |
| Kamera kalitesi | 80 |
| Ses kalitesi | 100 |
| Teknik kalite | 100 |

## Bulunan hatalar

- **MINOR** SCENE_006 `AJAN` 13.3-17.5 sn (ör. kare 470, 524): dev elin ön kolu hâlâ bileğe değil avucun ön yüzüne saplı; avucun alt köşesi kolun dışında kalıyor. Önceki turdan süren kusur. props[0].rot [-85,0,0] daha dik bir açıyla (ör. [-60,0,0]) önizlensin; düzelmezse PROP_002 modelinde ön kol avucun alt kenarına taşınsın
- **MINOR** SCENE_006 `AJAN` 15.7-17.5 sn (kare 470, 524): karakterin sallanan kolu gövdeye yalnızca bir köşesinden değiyor; dışa açıldığında omuzdan kopuk görünüyor. ANIM_017_WAVE içinde dışa yatma açısı azaltılsın veya omuz ekseni gövdeye yaklaştırılsın; scenes.json alanı yok
- **MINOR** SCENE_006 `AJAN` Dev elin başparmağı sağ kadraj kenarında kesiliyor (kare 398, 410, 434, 446, 470, 505); 13.3-13.7 sn'de karakterin ayakları da altta kesik. props[0].pos x değeri 9'dan yaklaşık 7'ye alınıp önizlensin (yön doğrulansın); ayaklar için camera.fov 62 yerine 66
- **MINOR** SCENE_002 `AJAN` 2.6-4.8 sn: eklenen iki kişiden yalnız biri görünüyor, o da sahne boyunca sol kenarda yarım kesik. 'Herkes' artık destekleniyor ama zayıf. characters[1] ve characters[2] start/end x değerleri kaydırılıp ikisi de sağ/sol boşlukta tam görünecek şekilde önizlensin ya da camera.shot MWS yerine WS
- **MINOR** SCENE_001 `AJAN` 1.7-2.6 sn (kare 50-77): lacivertli adamın başı ve şapkası sağ kenarda kesiliyor, bir ampul yüzünün önünden geçiyor (kare 77). İlk 0.4 sn'de direk mor giysili kadının önünde. characters[2].start [2.5,13.5] -> [3.5,13.5], end [-3,13.5] -> [-2,13.5]; kadınla mesafe ve ampul hizası önizlemede doğrulansın
- **MINOR** SCENE_004 `AJAN` Orbit'in iki ucunda kameraya çok yakın, ne olduğu anlaşılmayan gri bir nesne alt köşeye giriyor: kare 226 (7.53 sn, sol alt) ve kare 313 (10.43 sn, sağ alt). camera.guc ile orbit açısı biraz daraltılsın (ör. 0.85)

Yeniden render edilecek sahneler: yok

## Ölçümler

```json
{
 "teknik": {
  "boyut": [
   1080,
   1920
  ],
  "fps": "30/1",
  "kare": 525,
  "beklenen_kare": 525,
  "sure": 17.5,
  "kodek": [
   "h264",
   "aac"
  ]
 },
 "renk": {
  "SCENE_001": {
   "ornek": 186,
   "uyum": 0.99
  },
  "SCENE_002": {
   "ornek": 634,
   "uyum": 0.99
  },
  "SCENE_003": {
   "ornek": 639,
   "uyum": 1.0
  },
  "SCENE_004": {
   "ornek": 355,
   "uyum": 0.95
  },
  "SCENE_005": {
   "ornek": 792,
   "uyum": 0.92
  },
  "SCENE_006": {
   "ornek": 114,
   "uyum": 0.97
  }
 },
 "kamera": {
  "SCENE_001": {
   "hareket": "crane_down",
   "olcek_degisimi": 1.12,
   "kayma": 0.58,
   "olcum": 12
  },
  "SCENE_002": {
   "hareket": "track",
   "olcek_degisimi": 0.71,
   "kayma": 0.4,
   "olcum": 2,
   "not": "arka plan yetersiz, videodan ölçülemedi; geometriden doğrulandı"
  },
  "SCENE_003": {
   "hareket": "push_in",
   "olcek_degisimi": 1.08,
   "kayma": 0.02,
   "olcum": 7
  },
  "SCENE_004": {
   "hareket": "orbit",
   "olcek_degisimi": 0.71,
   "kayma": 0.36,
   "olcum": 12
  },
  "SCENE_005": {
   "hareket": "push_in",
   "olcek_degisimi": 1.0,
   "kayma": 0.0,
   "olcum": 0,
   "not": "arka plan yetersiz, videodan ölçülemedi; geometriden doğrulandı"
  },
  "SCENE_006": {
   "hareket": "pull_back",
   "olcek_degisimi": 0.98,
   "kayma": 0.27,
   "olcum": 12
  }
 },
 "ses": {
  "lufs": -13.8,
  "tepe": -1.4,
  "benzerlik": 0.992,
  "duyulan": "bu kasabada gökyüzüne bakmak yasak burada herkes yere bakarak yürü medenini sordum kimse söylemedi ama dün gece yukarıdan bir ses geldi dayanamadım kafamı kaldırdım yukarıdan biri bana el sallıyordu",
  "altyazi_kayma": 0.0,
  "en_kotu_kayma": 0.16,
  "eslesen": 27,
  "konusma_muzik_db": 11.2
 },
 "ajan": "görüşü eklendi"
}
```
# Production Studio

Hikâyeyi dikey 3D videoya çeviren, varlıklarını hatırlayan üretim hattı. Bütün araçlar açık kaynak ve yerelde çalışır, video başına API ücreti yoktur.

## Kullanım

```bash
./kurulum.sh                                                   # bir kez, yaklaşık 6 GB
.venv/bin/python pipeline/studyo.py yeni   PROJECT_002_AD      # örnek sahne dosyasıyla klasör açar
.venv/bin/python pipeline/studyo.py uret   PROJECT_002_AD --onizleme
.venv/bin/python pipeline/studyo.py uret   PROJECT_002_AD      # yarıda kalırsa aynı komut devam eder
.venv/bin/python pipeline/studyo.py durum  PROJECT_002_AD
.venv/bin/python pipeline/studyo.py onayla PROJECT_002_AD      # yalnızca PASS alan video onaylanır, yayın yapmaz
.venv/bin/python pipeline/varlik.py ara    kaptan
.venv/bin/python pipeline/varlik.py surum  CHAR_001 ust=#cc3344
.venv/bin/python quality-control/kendini_sina.py PROJECT_001_GOKYUZU
```

Claude ile: "Şu hikâyeyi videoya çevir" demek yeterli. `.claude/skills/studyo` izlenecek yolu, `.claude/agents/kalite-kontrol.md` bağımsız denetçiyi tanımlar.

## Parçalar

| Klasör | İş |
|---|---|
| `assets/` | Kalıcı varlıklar. Her biri `ID/v001/asset.json`: görünüm, üretim tarifi, sürüm |
| `asset-database/` | `studio.db`: varlık, kullanım, aşama, hata ve kalite kayıtları. Varlık dizini `varlik.py esitle` ile kurulur |
| `engine/` | three.js motoru. `modeller.js` modeller, `kamera.js` kamera yönetmeni, `studyo.js` sahne oynatıcı |
| `pipeline/` | Plan, ses, zaman, çizim, kurgu aşamaları. Girdisi değişmeyen aşama ve sahne atlanır |
| `quality-control/` | Üretimden bağımsız denetçi, otomatik düzeltici ve denetçinin sınavı |
| `projects/` | Her video ayrı klasörde. Değiştirilecek tek dosya `scene_data/scenes.json` |

Kayıtlı bir varlık sürümü değiştirilemez, `esitle` özet farkını görünce durur. Yeni görünüm yeni sürümdür.

Yeni model türü (örneğin bir araba) `engine/modeller.js` içinde bir kurucu ister, bu iş varlık başına bir kez yapılır.

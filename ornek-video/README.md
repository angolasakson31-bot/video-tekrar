# Fener Kasabası – örnek video

Hazır görüntü/video uygulaması kullanılmadan, kodla üretilmiş 61 saniyelik dikey video.

1. `senaryo.json` – hikâye
2. `seslendir.py` – Türkçe seslendirme (Chatterbox Multilingual, MIT)
3. `kurgu.py KAYIT_KLASORU WHISPER_MODELI` – en iyi kayıtları seçer, `zaman.json` ve `altyazi.ass` yazar
4. `muzik.py` – müzik ve efektleri sentezler
5. `npm install`, sonra `node ciz.cjs kareler kareler 0 1` – 3B kareleri çizer (`modeller.js`, `sahneler.js`)
6. `./birlestir.sh` – videoyu oluşturur

Yazı tipi: Montserrat (OFL).

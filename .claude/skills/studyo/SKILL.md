---
name: studyo
description: Kullanıcı yeni bir hikâye verdiğinde veya var olan hikâye videosunda değişiklik istediğinde kullan. production-studio ile hikâyeyi dikey 3D videoya çevirir.
---
# Stüdyo: yeni hikâye

Kod yazma, motoru okuma. Yalnızca JSON yaz ve komut çalıştır. `PY=production-studio/.venv/bin/python` (yoksa önce `production-studio/kurulum.sh`).

1. `$PY production-studio/pipeline/studyo.py yeni PROJECT_00N_AD`. Hikâyeyi `source_story/` içine koy.
2. `script/senaryo.json`: karakterler, mekânlar, zaman çizgisi, nesneler, gerilim ve duygu noktaları, sonuç, `kaynak_gerekli`. Gerçek olaysa kaynakları `research/` içine yaz, bilinmeyeni uydurma.
3. Varlık ara: `$PY production-studio/pipeline/varlik.py ara` listeyi verir. Var olanı kullan. Kıyafet ya da renk değişecekse `varlik.py surum`. Yeni varlık yalnızca kütüphanede karşılığı yoksa.
4. `scene_data/scenes.json` yaz. Tam örnek: `templates/scenes.ornek.json`.
5. `$PY production-studio/pipeline/studyo.py uret PROJE --onizleme`, `renders/onizleme.jpg` dosyasına bak, sahneleri düzelt.
6. `$PY production-studio/pipeline/studyo.py uret PROJE` (arka planda). Yarıda kalırsa aynı komut devam eder.
7. `kalite-kontrol` ajanını çalıştır. CRITICAL veya MAJOR bulursa yalnızca ilgili sahneyi düzeltip 6'yı tekrarla, en fazla 3 tur.
8. Videoyu ve `quality_reports/rapor.md` özetini kullanıcıya göster. Yayınlama. Onay gelirse `studyo.py onayla PROJE`.

## Sahne kuralları
- Hikâye: tuhaf kural, kuralın bozulması, korkulanın iyi çıkması, duygusal son. Şablona zorlama. Kısa, somut, çocuk ağzından cümleler. Sahne 2–4 saniye.
- Zaman: `at`, `until`, `go` değerleri 0-1 oran ya da `"@kelime+0.2"` (o kelime söylenince).
- Kamera: `shot` EWS WS FS MWS MS MCU CU ECU; `angle` eye low high birds top dutch side threequarter; `move` static push_in dolly_in pull_back dolly_out slow_zoom orbit pan tilt_up tilt_down crane_up crane_down track follow; `azimuth` 0 yüzün önü, 90 yan, 180 arka; `guc` 0-1 hareket miktarı; `height`, `headroom`, `elevation`, `dof`, `subject`, `point`, `ease` isteğe bağlı.
- Duygu yakın plan, mekân geniş plan, yürüyüş track, gerilim orbit veya push_in, sakin an static. Yürüyüş yönü ardışık sahnelerde ekranda aynı kalsın.
- Yüzler: normal mutlu kizgin bagiran korku uzgun hayran sinsi kirp. Konuşan karaktere `"talk":true`.
- Atmosfer: gunduz gece safak. Zemin düzeni ve yürünebilir alan mekânın `asset.json` dosyasında.

## Film dili (PROJECT_002 ve sonrası bunu kullan)
Tam örnek: `projects/PROJECT_002_PAMUK/script/sahneler.py` (çekim listesini `scenes.json` dosyasına çevirir).
- Serbest kamera: `move:"path"`, `keys:[{at,pos,look,fov,roll}]`; `pesinde:true` özneyi izler, `uc` kesme anındaki hız. Plan kesilirken kamera hâlâ hareket etsin.
- Geçiş: `cikis`/`giris` `{tip:"savur"|"dal",yon,sure}`; iki planı bağlamak için ikisinde de aynı `yon`. Aynı kadrajda eşleşen kesme en güçlüsü. Geçişi her kesmeye koyma, 4–6 yer yeter.
- `sars:[{at,guc,sonum|surekli}]` sarsıntı, `el` elde kamera, `golge` büyük nesnede 34–46.
- Oyunculuk: `face` liste olabilir (dönüş), `titre`, `faz`; yüzler ayrıca aglayan hapsu gidik sus. Her planda ön, orta ve arkada bir şey olsun, ayakta boş duran kalmasın.
- Canlı nesne: `p:{...}` durum değeri (`keys` içinde de). Dev kedi PROP_005: bas goz bx by gul agiz kabar kulak uza egil egim mir kiz gizliKunye.
- Uzun ve ürkütücü film örneği (3 dk, 75 plan): `projects/PROJECT_003_UZUN_DEV/script/sahneler.py`. Dev PROP_013: `bebek` 1 iken ürkütücü, 1.9 iken sevecen; `egil` gövdeyi eğince kolu öne almak için `rx` = eğim + istenen açı. Dev evin içine bakacaksa y yaklaşık -18, z 16.
- Oda ENV_003/004/005: kamera -z tarafında, pencere z=6.6, zemin y=2; perde PROP_015-017 (`ac aralik golge gx gs esin`). Kamera +z yönüne baktığında ekranın sağı -x'tir.
- Sahne alanları: `yagmur:true`, `simsek:[{at}]`, `pencereSon:[{at,k}]` (evlerin ışığı söner), `isikGuc`, `dev_sesi:true|"kelime"` (kalın ses), karakterde `yuk`/`yukAt` (zeminden yükseklik).
- Atmosfer ayrıca: meydan_gunduz ani kabus aksam korku firtina oda_gece oda_lamba. Bilerek yapılan kural dışı kadraj: sahneye `niyet:{KOD:"gerekçe"}`.

## Hazır ses kaydı (ör. Google sesi)
- Uzun kayıtları cümlelere böl: `pipeline/ses_bol.py PROJE ETIKET kayit1.wav ...`. Sonra scenes.json'a `ses_kaydi:"ETIKET"`, tempo için `speed` ve cümleler arası denge için `hece_hizi` (PROJECT_003: 1.3 / 6.9).
- Ses rengi: `mix.ses` bir ffmpeg süzgeç zinciridir, yalnız kurguda uygulanır; süre değişmediği için yeniden çizim gerekmez (örnek: PROJECT_003, daha tok ses).
- API anahtarı asla depoya yazılmaz. Google sesine uzun talimat verme, yüksek sesle okur; `[excited] [fast]` gibi kısa etiket yeter.
- `SES_CUMLE` uyarısında denetçi kısa cümleyi bir de tek başına dinler (rapor: `ikinci_dinleme`).

## Kurma Kolu köyü (PROJECT_004, en güncel örnek)
Örnek: `projects/PROJECT_004_KURMA_KOLU/script/sahneler.py` (birinci ağız anlatım, 54 plan, ~2:17). Varlıklar `pipeline/paket4.py` ile kuruldu.
- Köy ENV_006: yuvarlak meydan, çeşme ortada (0,0), bank (7.5,-10.5); kamera -z tarafında durur. Kahraman evler: firin -30°, okul 0°, muhtar 30°; `H(ev,lx,lz,y)` evin yerel noktasını dünyaya çevirir. Direklere dikkat: lambalar (12.4,-9.6) (-12,-11) (±19.6,9) (±7.4,20.5).
- Açılan ev PROP_029/030/031: `p:{ac,perde,isik}`. Ev içi ENV_007/008.
- Karakter alanları: `kol:[{at,deg}]` sırttaki kurma kolu, `donuk:true|{at,until}` donup solma, `donukYuz`, `yatik`. Sahnede `donukDunya:true` bütün köyü durdurur.
- Eşyayı ele verme: prop'ta `elde:"CHAR_x"`, `ofs`, `egim`.
- Geçişler ayrıca: `don` (kamera döner), `kapak` (göz kapağı; `sure`,`bekle`), `isik` (beyaz parlama).
- Hızlı kontrol: önce `denetci.py PROJE --on`; kadrajı yalnız birkaç karede `render.cjs anlar` ile dene, tam çizimi en sona bırak. Çizim sürerken motor ve sahne dosyalarına dokunma.
- Ellere yakın plan: kolun karşı tarafından çek, yoksa kol eli kapatır. Şapkalı ve eğilen karakterde bakış noktasını yüzün hizasına indir.

## İki Ay (PROJECT_005, en güncel örnek: dev ölçek, canavar, hızlı kurgu)
- Modeller `engine/modeller5.js`, varlık/ses/atmosfer `pipeline/paket5.py`. 60 çekim / 111 sn: ortalama 1,85 sn, her çekimde tek fikir.
- PROP_041 canavar (+z'ye bakar; kameraya dönük için rot 180; scale 8 = dağ gibi). p: `agiz` 0-1, `goz` 0-100 açık göz sayısı, `gor` 0-1 karanlıktan belirme, `rim` kenar ışığı, `isik` olta, `sark` oltayı yüzün önüne indirir, `yut` oltayı ağza alır, `karin` yarık, `ic` karındaki yıldızlar. Anahtar karede yazılmayan p 0 sayılır: hep `dol()` ile doldur.
- PROP_039/040 ay (`goz`, `cizgi` kapalı göz, `bak`; aşağıdan bakılıyorsa egim 24-36). PROP_042 yıldız patlaması (k), PROP_043 yıldızlı gök, PROP_044 on bin fener (`yan`, `son`), PROP_045/046 kalabalık (kol, hop). ENV_009 tabelasız gece köyü, ENV_010 geniş çayır. Atmosfer `ay_*`.
- Hedefi uzak çekimde `sars` uzaklıkla büyür: 0,06-0,3 kullan. Köyde kamera z > -31 kalsın (giriş takı -32'de).
- Canavarın sesi: Kore + hafif perde + `aecho`; efekti artırınca yazı çözücü de insan da anlamıyor, mutlaka geri dinlet.

## Kullanıcının seçtiği ses (en güncel: "Tiz 3")
- Kendine has, tiz, hafif çatlak masalcı; coşkulu, bir çırpıda, ASLA çocuksu değil. Ham kayıt Puck, yönerge "mature adult storyteller, fast, in one breath, no pauses"; cümle içi üç nokta ve gereksiz virgül kullanma.
- İşleme: `templates/ses_olgun.ornek.py` (70 ms üstü bütün boşlukları keser, Tiz 3 zinciri). Süre ~90 sn.
- Kötü karakter çizgi film gibi olmasın, gerçekten ürkütsün.

## Önceki ses ayarı (ham kayıt için geçerli)
- Anlatıcı Google sesi **Puck**, coşkulu ve hızlı: etiketler `[very excited, energetic, fast]`, `[shocked, amazed]`, `[thrilled, shouting with joy, fast]`; cümleler ünlemli ve kısa. Hedef saniyede ~3 kelime, hızlandırma en çok 1.28 (rubberband, formant korunur), cümle arası en çok 0.17 sn. Kızgın/panik yan karakter Fenrir, kalın yaşlı/dev ses Algenib, kadın Kore.
- Örnekler: `templates/ses_bloklari.ornek.py`, `templates/ses_montaj.ornek.py`. Ücretsiz Google kotası günlük ve model başına az: bölümleri birleştir, modelleri sırayla kullan.
- Hikâye tercihi: ilk saniyede dev ve imkânsız görüntü, özgün ve gerçekten ürkütücü kötü karakter, zekice yenilgi, renk dönüşümü, yorum yazdıran açık son.

## Kuyudaki Ses'ten gelenler (PROJECT_006)
- `engine/modeller6.js`: `kuyu` (poz: isik, kaya, el = taşan parmaklar, kucuk = çocuk eli, vur), `kuyuAdam` (boy, egil, kol, uzan, isik, yut, ic = kendi içine çöküş, maske), `yuzCik` (yüzü maske gibi çıkarma, `basta:"CHAR_..."` ile başa takılır), `kuyuIci` (yüzlerle dolu tünel), `ayna` (parla, ic, isin), `esya` (kasik / traktor / araba; alt = altın, tas = taş), `golge` (altı kollu duvar gölgesi), `izler`.
- `sabit` ifadesi: göz kırpmayan donuk gülüş. Korku için `mutlu` yerine bunu kullan.
- Korkutan şey parça parça gelir: önce ses, sonra parmaklar, sonra yanlış duran çocuk, sonra gölge, en son bütün gövde.
- Kısa kötü karakter cümlesi tek kelime olmasın ("Canlı." anlaşılmadı, "Bu sefer canlı istiyorum." anlaşıldı).
- Başa takılan parça denetçide karakterin kendisi sayılır; ayna gibi çekimlerde `subject="PROP_..."` ver.

## Hikâye temeli (kullanıcının kendi cevapları, yeni hikâyede tekrar sorma)
- Ana duygu: merak. Kuyudaki Ses "karışıktı, merak ettirmedi": tek kural, tek soru, az kişi, tek ters köşe.
- Süre 60-75 sn. Her hikâye tamamen ayrı, seri veya ortak dünya yok.
- Kötü karakter görünür ve sade olur; çözüm tek ve hemen anlaşılan bir harekettir. Son açık ve ters köşeli.
- Anlatan: hikâyedeki çocuğun kendisi, genç erkek sesi (16-18), çocuksu değil, kelime arası boşluksuz. Tiz 3 bırakıldı.
- Karakterler yalnız vurucu yerde bir iki kısa söz söyler. Kan yok.
- Önce hikâye metni onaylanır, sonra ses örnekleri gösterilir, sonra video biter.
- Eski videolar hakkında soru sorma, yalnız yeni hikâyeyi konuş.
- Yüz Kişilik Köy: hem 13-20 yaş hem yetişkin için ayrı birer örnek istendi.

## Anlatım tonu (çok izlenen Türkçe korku hikâyelerinden, 2026-27)
- Sakin ve düz başla, heyecanı baştan harcama. Kelime arası boşluk yok; yalnız sürprizden hemen önce 0,4-0,5 sn sus.
- En korkunç sözü bağırma, sesi alçalt. Son cümle kısa, yavaş ve düz.
- Karakterler ayrı seslerle konuşsun (rakiplerin zayıf yanı hep aynı ses).
- Google anahtarı yoksa Chatterbox: `c` harfi "k" okunuyor, seslendirme metninde `dj` yaz. Başa gelen fazla heceyi kes, her cümleyi 2-4 kez okutup yazıya çevirerek seç.
- Chatterbox sesini kullanıcı "çok kötü" buldu, artık kullanma. Google sesi (`gemini-3.8-flash-tts`) kullan, hikâyeyi tek seferde baştan sona okut.
- `#` başlıklı uzun yönerge yazma, model onu da yüksek sesle okuyor. Kısa köşeli parantez etiketi yaz. Her kaydı baştan sona yazıya çevirip kontrol et.

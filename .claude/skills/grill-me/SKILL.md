---
name: grill-me
description: Kullanıcı "grill me", "beni sorguya çek", "bana soru sor" dediğinde veya bir fikri/planı yapmadan önce netleştirmek istediğinde kullan. Fikri tek tek sorularla didikler, sonunda kısa bir karar özeti çıkarır.
---
# Grill me: fikri sorularla netleştir

Amaç: işe başlamadan önce fikirdeki bütün belirsizlikleri bitirmek. Bu sırada hiçbir şey üretme, çizme, kaydetme.

1. Konuyu kullanıcının yazdığından al (ör. `/grill-me yeni hikâye: konuşan dağ`). Konu yoksa önce onu sor.
2. Cevabı projede, `studyo` rehberinde veya sohbette olan şeyi sorma; kendin bak.
3. Karar ağacını çıkar; önce diğer kararları değiştirecek olanları sor (ör. hikâye, kötü karakter), ayrıntıları sonra.
4. Soruları AskUserQuestion ile sor. Birbirine bağlı kararları sırayla, bağımsız olanları en çok 3'ü bir arada. Her soruda ilk seçenek kendi önerin olsun, "(Önerilen)" yaz ve nedenini bir cümleyle söyle.
5. Çekinme: zayıf, klişe veya çelişkili bir yer görürsen açıkça söyle ve daha iyisini öner. Belirsiz cevabı ("güzel olsun") örnek vererek somutlaştır.
6. Yeni cevap yeni belirsizlik doğuruyorsa onu da sor. Sonucu değiştirmeyecek şeyi sorma. Kullanıcı "yeter" derse dur, kalanları kendi önerinle doldur ve hangileri olduğunu söyle.
7. Sonunda özet yaz: alınan kararlar, senin varsaydıkların, ilk yapılacak iş. Onay al, sonra başla.

Hikâye videosu için bakılacaklar: ilk saniyedeki görüntü, kötü karakterin görünüşü ve kuralı, neden korkutucu olduğu, zekice yenilgi, son cümle, anlatıcının sesi ve temposu, süre, renk ve ışık, önceki videolarda beğenilmeyen şeyler.

Dil sade Türkçe; teknik terim kullanma.

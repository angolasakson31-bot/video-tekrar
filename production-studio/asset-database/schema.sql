CREATE TABLE IF NOT EXISTS varlik(id TEXT,surum INT,kategori TEXT,ad TEXT,aciklama TEXT,yol TEXT,yontem TEXT,tarif TEXT,seed TEXT,referans TEXT,sha TEXT,eklendi TEXT,PRIMARY KEY(id,surum));
CREATE TABLE IF NOT EXISTS kullanim(proje TEXT,varlik TEXT,surum INT,sahne TEXT,PRIMARY KEY(proje,varlik,surum,sahne));
CREATE TABLE IF NOT EXISTS asama(proje TEXT,asama TEXT,durum TEXT,ozet TEXT,sure REAL,not_ TEXT,zaman TEXT,PRIMARY KEY(proje,asama));
CREATE TABLE IF NOT EXISTS hata(proje TEXT,asama TEXT,mesaj TEXT,zaman TEXT);
CREATE TABLE IF NOT EXISTS kalite(proje TEXT,tur INT,karar TEXT,rapor TEXT,zaman TEXT);

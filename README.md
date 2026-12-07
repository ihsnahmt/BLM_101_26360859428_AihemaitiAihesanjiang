# BLM101 – Mini CPU Akümülatör Simülatörü

## 👤 Öğrenci Bilgileri

| Bilgi | |
|---|---|
| **Ad Soyad** | AIHEMAITI AIHESANJIANG |
| **Öğrenci Numarası** | 26360859428 |
| **Bölüm** | Bursa Teknik Üniversitesi – Bilgisayar Mühendisliği |
| **Ders** | BLM101 Bilgisayar Mühendisliğine Giriş |

## 📌 Proje Konusu

**4. Proje – Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü**

Kitap referansı: Chapter 2 (2.1 Computer Architecture, 2.3 Program Execution: Fetch, Decode, Execute)

Bu proje, akümülatör tabanlı basit bir işlemcinin çalışmasını Python ile taklit eder. Kullanıcının girdiği komutlar hafızaya yazılır, işlemci de bu komutları **Getir (Fetch) → Çöz (Decode) → Yürüt (Execute)** döngüsüyle sırayla çalıştırır. Her adımda Program Sayacı (PC) ve Akümülatör (ACC) değerleri ekrana basılır.

## 📁 Dosya Yapısı

```
BLM101_26360859428_AihemaitiAihesanjian
├── src/
│   └── cpu_simulator.py   # Simülatörün kaynak kodu
├── sunum.pdf              # Konu anlatım sunumu
└── README.md              # Bu dosya
```

## ⚙️ Kurulum ve Çalıştırma

**Gereksinim:** Python 3.8 veya üzeri. Harici kütüphane kullanılmamıştır, ek kurulum gerekmez.

1. Repoyu bilgisayarınıza indirin:
   ```bash
   git clone https://github.com/KULLANICI_ADI/BLM101_OgrenciNo_AdSoyad.git
   cd BLM101_OgrenciNo_AdSoyad
   ```
2. Programı çalıştırın:
   ```bash
   python src/cpu_simulator.py
   ```
   (Bazı sistemlerde `python3 src/cpu_simulator.py` yazmak gerekebilir.)

## 🖥️ Desteklenen Komutlar

| Komut | Anlamı | Akümülatöre etkisi |
|---|---|---|
| `LOAD X` | X sayısını akümülatöre yükle | `ACC = X` |
| `ADD X` | X sayısını akümülatöre ekle | `ACC = ACC + X` |
| `SUB X` | X sayısını akümülatörden çıkar | `ACC = ACC - X` |
| `MUL X` | Akümülatördeki değeri X ile çarp | `ACC = ACC * X` |
| `HALT` | Programı durdur | – |

Komutlar büyük/küçük harf fark etmeden yazılabilir (`add 5` ve `ADD 5` aynıdır). En fazla 10 komut girilebilir.

## ▶️ Örnek Çalışma

Girilen program: `LOAD 10`, `ADD 5`, `SUB 3`, `MUL 2`, `HALT`

```
--- Döngü 1 ---
  Fetch   : IR <- "LOAD 10"  (PC artık 1)
  Decode  : İşlem = LOAD, Sayı = 10
  Execute : ACC 0 -> 10
  PC: 1 | Akümülatör: 10

--- Döngü 2 ---
  Fetch   : IR <- "ADD 5"  (PC artık 2)
  Decode  : İşlem = ADD, Sayı = 5
  Execute : ACC 10 -> 15
  PC: 2 | Akümülatör: 15

--- Döngü 3 ---
  Fetch   : IR <- "SUB 3"  (PC artık 3)
  Decode  : İşlem = SUB, Sayı = 3
  Execute : ACC 15 -> 12
  PC: 3 | Akümülatör: 12

--- Döngü 4 ---
  Fetch   : IR <- "MUL 2"  (PC artık 4)
  Decode  : İşlem = MUL, Sayı = 2
  Execute : ACC 12 -> 24
  PC: 4 | Akümülatör: 24

--- Döngü 5 ---
  Fetch   : IR <- "HALT"  (PC artık 5)
  Decode  : İşlem = HALT
  Execute : HALT, işlemci durduruldu.
  PC: 5 | Akümülatör: 24

===== PROGRAM BİTTİ =====
Sonuç (Akümülatör): 24
```

## 🧠 Proje ve Algoritma Açıklaması

### Simüle edilen yazmaçlar (Registers)

| Yazmaç | Koddaki değişken | Görevi |
|---|---|---|
| **PC** (Program Counter) | `pc` | Sıradaki komutun hafızadaki adresini tutar. Başlangıçta 0'dır. |
| **IR** (Instruction Register) | `ir` | Hafızadan getirilen ve o an işlenen komutu tutar. |
| **ACC** (Accumulator) | `acc` | Tüm aritmetik işlemlerin sonucunun biriktiği tek yazmaçtır. Başlangıçta 0'dır. |

Hafıza (RAM), Python'da bir **liste** ile temsil edilir. Listenin indeksi komutun adresidir: `hafiza[0]` ilk komut, `hafiza[1]` ikinci komut, ...

### Makine döngüsü

İşlemci, `cpu_calistir()` fonksiyonundaki `while` döngüsünde HALT gelene kadar şu üç adımı tekrarlar:

1. **Fetch (Getir):** `hafiza[pc]` adresindeki komut IR'ye kopyalanır, ardından PC bir artırılır. PC, komut *getirildikten hemen sonra* arttığı için durum raporundaki PC her zaman bir sonraki komutu gösterir.
2. **Decode (Çöz):** IR'deki metin boşluktan bölünür; ilk parça işlem kodu (*opcode*, örn. `ADD`), ikinci parça işlenen (*operand*, örn. `5`) olur.
3. **Execute (Yürüt):** Opcode'a göre akümülatör güncellenir. Opcode `HALT` ise `calisiyor` değişkeni `False` yapılır ve döngü sona erer.

Döngü her adım sonunda `PC: x | Akümülatör: y` şeklinde durum raporu basar.

### Akış şeması

```
        ┌──────────────────────┐
        │ Komutları hafızaya   │
        │ yükle (program_yukle)│
        └──────────┬───────────┘
                   ▼
        ┌──────────────────────┐
        │ PC = 0, ACC = 0      │
        └──────────┬───────────┘
                   ▼
        ┌──────────────────────┐
   ┌───▶│ FETCH: IR = hafiza[PC]│
   │    │        PC = PC + 1    │
   │    └──────────┬───────────┘
   │               ▼
   │    ┌──────────────────────┐
   │    │ DECODE: opcode,      │
   │    │         operand      │
   │    └──────────┬───────────┘
   │               ▼
   │    ┌──────────────────────┐
   │    │ EXECUTE: ACC güncelle│
   │    └──────────┬───────────┘
   │               ▼
   │      ┌─────────────────┐   Evet   ┌──────────┐
   │      │ Opcode HALT mı? ├─────────▶│  BİTİŞ   │
   │      └────────┬────────┘          └──────────┘
   │               │ Hayır
   └───────────────┘
```

### Fonksiyonlar

| Fonksiyon | Amacı |
|---|---|
| `komut_dogrula(satir)` | Kullanıcının yazdığı komutun geçerli olup olmadığını kontrol eder (bilinen komut mu, doğru sayıda parametre var mı, parametre tam sayı mı). |
| `program_yukle()` | Kullanıcıdan komutları tek tek alıp hafıza listesine ekler. HALT yazılınca girişi bitirir. |
| `hafizayi_goster(hafiza)` | Hafızadaki programı adresleriyle birlikte listeler. |
| `fetch(hafiza, pc)` | PC'deki komutu getirir, IR'yi ve artırılmış PC'yi döndürür. |
| `decode(ir)` | Komutu opcode ve operand olarak ayırır. |
| `execute(opcode, operand, acc)` | Komutu uygular; yeni ACC değerini ve işlemcinin çalışıp çalışmadığını döndürür. |
| `cpu_calistir(hafiza)` | Yazmaçları sıfırlar ve Fetch–Decode–Execute döngüsünü çalıştırır. |
| `ornek_program()` | Hazır bir örnek program döndürür. |
| `main()` | Ana menüyü gösterir ve kullanıcının seçimine göre işlemleri başlatır. |

### Hata kontrolü

- Tanınmayan komutlar (`FOO 3`), eksik parametre (`ADD`), fazla parametre (`HALT 5`) ve sayı olmayan parametre (`SUB x`) reddedilir; kullanıcıdan aynı adres için tekrar komut istenir.
- Kullanıcı 10 komut girip HALT yazmazsa program sonuna otomatik olarak HALT eklenir; böylece işlemci sonsuza kadar çalışmaz.

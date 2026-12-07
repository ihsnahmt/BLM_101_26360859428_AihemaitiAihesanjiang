# BLM101 – Mini CPU Akümülatör Simülatörü

## Öğrenci Bilgileri
- **Ad Soyad:** AIHEMAITI AIHESANJIAN
- **Öğrenci No:** 26360859428
- **Bölüm:** Bilgisayar Mühendisliği – Bursa Teknik Üniversitesi
- **Ders:** BLM101 Bilgisayar Mühendisliğine Giriş

## Proje Hakkında
Bu projede, akümülatör kullanan basit bir işlemci Python ile simüle edilmiştir. Program komutları hafızaya alır ve Fetch, Decode, Execute adımlarını sırayla uygular.

## Dosya Yapısı
```text
BLM101_26360859428_AihemaitiAihesanjian/
├── src/
│   └── cpu_simulator.py
├── sunum.pdf
└── README.md
```

## Çalıştırma
Python 3.8 veya üzeri yeterlidir. Ek bir kütüphane gerekmez.

```bash
python src/cpu_simulator.py
```

Bazı bilgisayarlarda `python` yerine `python3` kullanılabilir.

## Komutlar

| Komut | Görevi |
|---|---|
| `LOAD X` | X değerini ACC'ye yükler. |
| `ADD X` | X değerini ACC'ye ekler. |
| `SUB X` | X değerini ACC'den çıkarır. |
| `MUL X` | ACC değerini X ile çarpar. |
| `HALT` | Programı durdurur. |

Komutlar büyük veya küçük harfle yazılabilir. En fazla 10 komut girilebilir.

## Nasıl Çalışır?
- **PC:** Sıradaki komutun hafızadaki adresini tutar.
- **IR:** O anda çalıştırılan komutu tutar.
- **ACC:** İşlemlerin sonucunu saklar.
- **Fetch:** Komut hafızadan alınır ve PC bir artırılır.
- **Decode:** Komut, işlem kodu ve sayı olarak ayrılır.
- **Execute:** İşlem yapılır ve gerekiyorsa ACC güncellenir.

Komutlar Python listesinde tutulur. İşlemci, `HALT` komutuna ulaşana kadar bu üç adımı tekrarlar.

## Akış Şeması

```text
        ┌───────────────────────┐
        │  Programı hafızaya al │
        └───────────┬───────────┘
                    │
                    ▼
        ┌───────────────────────┐
        │     PC = 0, ACC = 0   │
        └───────────┬───────────┘
                    │
                    ▼
        ┌───────────────────────┐
   ┌───▶│ FETCH: Komutu getir   │
   │    │ IR = hafiza[PC]       │
   │    │ PC = PC + 1           │
   │    └───────────┬───────────┘
   │                │
   │                ▼
   │    ┌───────────────────────┐
   │    │ DECODE: Komutu çöz    │
   │    │ opcode ve operand     │
   │    └───────────┬───────────┘
   │                │
   │                ▼
   │    ┌───────────────────────┐
   │    │ EXECUTE: Komutu uygula│
   │    │ Gerekirse ACC'yi değiştir
   │    └───────────┬───────────┘
   │                │
   │                ▼
   │       ┌────────────────┐
   │       │ Komut HALT mı? │
   │       └───────┬────────┘
   │          Hayır│  Evet
   │               │    └──────────────▶ BİTİŞ
   └───────────────┘
```

## Örnek
Aşağıdaki komutlar çalıştırıldığında sonuç 24 olur:

```text
LOAD 10
ADD 5
SUB 3
MUL 2
HALT
```

İşlem sırası: `0 → 10 → 15 → 12 → 24`

## Kullanılan Fonksiyonlar
- `komut_dogrula()`: Komutun doğru yazılıp yazılmadığını kontrol eder.
- `program_yukle()`: Komutları kullanıcıdan alır.
- `hafizayi_goster()`: Komutları adresleriyle gösterir.
- `fetch()`: Sıradaki komutu hafızadan getirir.
- `decode()`: Komutu parçalara ayırır.
- `execute()`: Komutu uygular.
- `cpu_calistir()`: İşlemci döngüsünü çalıştırır.
- `ornek_program()`: Örnek komut listesini verir.
- `main()`: Ana menüyü açar.

## Hata Kontrolü
Geçersiz komutlar, eksik veya fazla parametreler ve sayı olmayan değerler kabul edilmez. Kullanıcı 10 komuttan sonra `HALT` yazmamışsa program sona otomatik olarak `HALT` ekler.

## Kaynak
BLM101 ders kitabı, Chapter 2:
- 2.1 Computer Architecture
- 2.3 Program Execution: Fetch, Decode, Execute

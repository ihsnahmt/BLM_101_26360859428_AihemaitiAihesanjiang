# ============================================================
# BLM101 Bilgisayar Mühendisliğine Giriş - Dönem Projesi
# Proje 4: Mini CPU Akümülatör Simülatörü
#
# Bu program, akümülatör tabanlı basit bir işlemciyi taklit eder.
# Kullanıcının girdiği komutlar hafızaya (bir listeye) yazılır,
# ardından işlemci bu komutları Fetch -> Decode -> Execute
# (Getir -> Çöz -> Yürüt) döngüsüyle tek tek çalıştırır.
# ============================================================

# Desteklenen komutlar ve kaç tane parametre (sayı) aldıkları
KOMUTLAR = {
    "LOAD": 1,   # LOAD X -> ACC = X
    "ADD": 1,    # ADD X  -> ACC = ACC + X
    "SUB": 1,    # SUB X  -> ACC = ACC - X
    "MUL": 1,    # MUL X  -> ACC = ACC * X
    "HALT": 0,   # HALT   -> programı durdur
}

# Hafızaya yazılabilecek en fazla komut sayısı
MAKS_KOMUT = 10


# Bu fonksiyon, kullanıcının yazdığı tek bir komut satırını kontrol eder.
# Komut geçerliyse (örn. "ADD 5") büyük harfe çevrilmiş halini döndürür,
# geçersizse None döndürür ve hatayı ekrana yazar.
def komut_dogrula(satir):
    parcalar = satir.strip().upper().split()

    if len(parcalar) == 0:
        print("  Hata: Boş komut girdiniz.")
        return None

    komut = parcalar[0]

    if komut not in KOMUTLAR:
        print("  Hata: '" + komut + "' tanınmayan bir komut.")
        return None

    beklenen = KOMUTLAR[komut]
    if len(parcalar) - 1 != beklenen:
        if beklenen == 0:
            print("  Hata: " + komut + " komutu sayı almaz.")
        else:
            print("  Hata: " + komut + " komutundan sonra bir sayı yazmalısınız.")
        return None

    # Parametre varsa gerçekten tam sayı mı diye bakıyoruz
    if beklenen == 1:
        try:
            int(parcalar[1])
        except ValueError:
            print("  Hata: '" + parcalar[1] + "' bir tam sayı değil.")
            return None

    return " ".join(parcalar)


# Bu fonksiyon, kullanıcıdan komutları tek tek alır ve hafıza listesine ekler.
# Kullanıcı HALT yazınca (veya sınıra gelince) giriş biter.
def program_yukle():
    hafiza = []
    print("\nKomutları teker teker giriniz (bitirmek için HALT yazın).")
    print("Örnek: LOAD 10, ADD 5, SUB 3, MUL 2, HALT\n")

    while len(hafiza) < MAKS_KOMUT:
        satir = input("  Adres [" + str(len(hafiza)) + "] > ")
        komut = komut_dogrula(satir)
        if komut is None:
            continue  # hatalı komutta aynı adresi tekrar sor

        hafiza.append(komut)
        if komut == "HALT":
            break

    # Kullanıcı HALT yazmadan sınıra geldiyse sona otomatik HALT eklenir
    if hafiza[-1] != "HALT":
        print("  Uyarı: Komut sınırına ulaşıldı, sona otomatik HALT eklendi.")
        hafiza.append("HALT")

    return hafiza


# Bu fonksiyon, hafızadaki programı adres numaralarıyla birlikte gösterir.
def hafizayi_goster(hafiza):
    print("\n----- HAFIZA (RAM) -----")
    for adres in range(len(hafiza)):
        print("  [" + str(adres) + "]  " + hafiza[adres])
    print("------------------------")


# FETCH (Getir): PC'nin gösterdiği adresteki komutu hafızadan alır.
# Komut, Komut Yazmacına (IR) kopyalanır ve PC bir sonraki adrese geçer.
def fetch(hafiza, pc):
    ir = hafiza[pc]
    pc = pc + 1
    return ir, pc


# DECODE (Çöz): IR içindeki metni işlem kodu (opcode) ve
# işlenen (operand) olarak ikiye ayırır. Örn: "ADD 5" -> ("ADD", 5)
def decode(ir):
    parcalar = ir.split()
    opcode = parcalar[0]
    if len(parcalar) > 1:
        operand = int(parcalar[1])
    else:
        operand = None
    return opcode, operand


# EXECUTE (Yürüt): Çözülen komutu akümülatör üzerinde uygular.
# Yeni akümülatör değerini ve işlemcinin çalışmaya devam edip
# etmeyeceğini (True/False) döndürür.
def execute(opcode, operand, acc):
    calisiyor = True

    if opcode == "LOAD":
        acc = operand
    elif opcode == "ADD":
        acc = acc + operand
    elif opcode == "SUB":
        acc = acc - operand
    elif opcode == "MUL":
        acc = acc * operand
    elif opcode == "HALT":
        calisiyor = False

    return acc, calisiyor


# Bu fonksiyon işlemcinin ana döngüsüdür. Yazmaçları sıfırlar ve
# HALT gelene kadar Fetch -> Decode -> Execute adımlarını tekrarlar.
def cpu_calistir(hafiza):
    pc = 0          # Program Sayacı: sıradaki komutun adresi
    ir = ""         # Komut Yazmacı: o an işlenen komut
    acc = 0         # Akümülatör: işlemlerin sonucunun tutulduğu yazmaç
    calisiyor = True
    adim = 1

    print("\n===== CPU ÇALIŞIYOR =====")
    print("Başlangıç -> PC: " + str(pc) + " | Akümülatör: " + str(acc))

    while calisiyor and pc < len(hafiza):
        print("\n--- Döngü " + str(adim) + " ---")

        # 1) FETCH
        ir, pc = fetch(hafiza, pc)
        print("  Fetch   : IR <- \"" + ir + "\"  (PC artık " + str(pc) + ")")

        # 2) DECODE
        opcode, operand = decode(ir)
        if operand is None:
            print("  Decode  : İşlem = " + opcode)
        else:
            print("  Decode  : İşlem = " + opcode + ", Sayı = " + str(operand))

        # 3) EXECUTE
        eski_acc = acc
        acc, calisiyor = execute(opcode, operand, acc)
        if calisiyor:
            print("  Execute : ACC " + str(eski_acc) + " -> " + str(acc))
        else:
            print("  Execute : HALT, işlemci durduruldu.")

        # Her adım sonunda durum raporu
        print("  PC: " + str(pc) + " | Akümülatör: " + str(acc))
        adim = adim + 1

    print("\n===== PROGRAM BİTTİ =====")
    print("Sonuç (Akümülatör): " + str(acc))
    return acc


# Bu fonksiyon, kullanıcı komut yazmak istemezse hazır bir örnek program döndürür.
def ornek_program():
    return ["LOAD 10", "ADD 5", "SUB 3", "MUL 2", "HALT"]


# Ana menü: kullanıcıya ne yapmak istediğini sorar.
def main():
    print("========================================")
    print("     MINI CPU AKÜMÜLATÖR SİMÜLATÖRÜ")
    print("========================================")

    while True:
        print("\n1- Kendi programımı yaz ve çalıştır")
        print("2- Örnek programı çalıştır (LOAD 10, ADD 5, SUB 3, MUL 2, HALT)")
        print("3- Çıkış")
        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            hafiza = program_yukle()
        elif secim == "2":
            hafiza = ornek_program()
        elif secim == "3":
            print("Çıkış yapılıyor...")
            break
        else:
            print("Geçersiz seçim, tekrar deneyin.")
            continue

        hafizayi_goster(hafiza)
        cpu_calistir(hafiza)


# Dosya doğrudan çalıştırıldığında main() fonksiyonu başlar
if __name__ == "__main__":
    main()

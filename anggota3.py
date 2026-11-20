import platform
import random

# ===== ARRAY KARTU =====
warna_kartu = ["Merah", "Kuning", "Hijau", "Biru"]

deck = []
for warna in warna_kartu:
    deck.append((warna, "0"))
    for nilai in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "Skip", "+2"]:
        deck.append((warna, nilai))
        deck.append((warna, nilai))
for i in range(4):
    deck.append(("Hitam", "Wild"))       # Wild : hanya pilih warna
    deck.append(("Hitam", "Wild +4"))    # Wild +4 : lawan ambil 4 kartu + pilih warna
random.shuffle(deck)


def nama(kartu):
    if kartu[0] == "Hitam":
        return kartu[1]
    return kartu[0] + " " + kartu[1]


def ambil(tangan, jumlah):
    for i in range(jumlah):
        if len(deck) > 0:
            tangan.append(deck.pop())


def bisa(kartu, atas, warna_aktif):
    return kartu[0] == "Hitam" or kartu[0] == warna_aktif or kartu[1] == atas[1]


def pilih_warna(manusia):
    if not manusia:
        return random.choice(warna_kartu)
    while True:
        n = input("Pilih warna (1.Merah 2.Kuning 3.Hijau 4.Biru) : ")
        if n in ["1", "2", "3", "4"]:
            return warna_kartu[int(n) - 1]


# ===== MEMAINKAN KARTU + EFEKNYA =====
def mainkan(kartu, tangan, lawan, manusia):
    tangan.remove(kartu)
    print("Dimainkan :", nama(kartu))
    warna_aktif = kartu[0]
    lewati = False

    if kartu[1] == "+2":
        print("Lawan ambil 2 kartu dan dilewati")
        ambil(lawan, 2)
        lewati = True
    elif kartu[1] == "Wild +4":
        warna_aktif = pilih_warna(manusia)
        print("Lawan ambil 4 kartu dan dilewati, warna menjadi", warna_aktif)
        ambil(lawan, 4)
        lewati = True
    elif kartu[1] == "Wild":
        warna_aktif = pilih_warna(manusia)
        print("Warna menjadi", warna_aktif)
    elif kartu[1] == "Skip":
        print("Lawan dilewati")
        lewati = True
    else:
        # kartu angka : boleh ditumpuk dengan angka sama (warna boleh beda)
        while True:
            sama = [k for k in tangan if k[1] == kartu[1]]
            if len(sama) == 0:
                break
            if manusia:
                for i, k in enumerate(sama, start=1):
                    print(f"  {i}. {nama(k)}")
                p = input("Tumpuk nomor (0 = selesai) : ")
                if not p.isdigit() or not 1 <= int(p) <= len(sama):
                    break
                kartu = sama[int(p) - 1]
            else:
                kartu = sama[0]
            tangan.remove(kartu)
            print("Menumpuk :", nama(kartu))
            warna_aktif = kartu[0]

    return kartu, warna_aktif, lewati


# ===== PROGRAM UTAMA =====
pemain = []
komputer = []
ambil(pemain, 7)
ambil(komputer, 7)

atas = deck.pop()
while not atas[1].isdigit():             # kartu pertama harus kartu angka
    deck.insert(0, atas)
    atas = deck.pop()
warna_aktif = atas[0]
giliran_pemain = True

while len(pemain) > 0 and len(komputer) > 0:
    print("\n" + "=" * 40)
    print("Kartu atas :", nama(atas), "| Warna aktif :", warna_aktif)
    print("Sisa kartu komputer :", len(komputer))

    if giliran_pemain:
        for i, k in enumerate(pemain, start=1):
            print(f"  {i}. {nama(k)}")
        p = input("Pilih nomor kartu (0 = ambil kartu) : ")
        if p == "0":
            ambil(pemain, 1)
            giliran_pemain = False
        elif p.isdigit() and 1 <= int(p) <= len(pemain) and bisa(pemain[int(p) - 1], atas, warna_aktif):
            atas, warna_aktif, lewati = mainkan(pemain[int(p) - 1], pemain, komputer, True)
            giliran_pemain = lewati
        else:
            print("Pilihan tidak valid atau kartu tidak bisa dimainkan!")
    else:
        bisa_main = [k for k in komputer if bisa(k, atas, warna_aktif)]
        if len(bisa_main) > 0:
            atas, warna_aktif, lewati = mainkan(bisa_main[0], komputer, pemain, False)
            giliran_pemain = not lewati
        else:
            print("Komputer mengambil 1 kartu")
            ambil(komputer, 1)
            giliran_pemain = True

print("\n" + "=" * 40)
if len(pemain) == 0:
    print("Selamat, Anda menang!")
else:
    print("Komputer menang!")
print("Nama Komputer\t: ", platform.node())

from random import randint
from main.py import kartu_cocok            # validasi kartu (bagian Syahla)
from main.py import daftar_kartu_cocok
from main.py import ada_kartu_cocok

WARNA = ("Merah", "Kuning", "Hijau", "Biru")                        # tuple: data tetap
ANGKA = ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9")          # tuple: kartu angka biasa
EFEK_KARTU = {"+2": 2, "+4": 4}                                     # dictionary: jumlah kartu tambahan
HIASAN_HASIL = {"menang": "*", "kalah": "---"}                    # dictionary: hiasan teks hasil

deck = []   # list: tumpukan kartu (isinya tuple)


def kocok_deck():
    # Mengocok deck: tiap posisi ditukar dengan posisi acak
    for i in range(len(deck)):
        j = randint(0, len(deck) - 1)
        sementara = deck[i]
        deck[i] = deck[j]
        deck[j] = sementara


def buat_deck():
    # Membuat dan mengocok deck baru (52 kartu)
    deck.clear()
    for warna in WARNA:
        for angka in ANGKA:
            deck.append((warna, angka))
        deck.append((warna, "+2"))            # +2 ada pada tiap warna
    for i in range(4):
        deck.append(("Bebas", "+4"))
        deck.append(("Bebas", "Ganti Warna"))
    kocok_deck()


def ambil_satu():
    # Mengambil satu kartu dari deck; jika deck habis, buat deck baru
    if len(deck) == 0:
        buat_deck()
    return deck.pop()


def ambil_kartu(jumlah=7):
    # Membagikan 'jumlah' kartu untuk satu pemain (dipanggil main)
    hasil = []
    for i in range(jumlah):
        hasil.append(ambil_satu())
    hasil.sort()   # urutkan agar kartu sewarna berkelompok
    return hasil


def pisah_kartu(kartu):
    # ("Merah", "5") -> ("Merah", "5")  (mengembalikan dua nilai sekaligus)
    return kartu[0], kartu[1]


def kartu_awal():
    # Kartu pertama di meja: harus kartu angka biasa (bukan +2 / Bebas)
    terpilih = None
    while terpilih == None:
        for kartu in deck:
            if terpilih == None and kartu[1] in ANGKA:
                terpilih = kartu
        if terpilih == None:
            buat_deck()
    deck.remove(terpilih)
    return terpilih


def tambah_kartu(tangan, jumlah=1, giliran=-1):
    # Menambah kartu ke tangan pemain. Kartu baru hanya ditampilkan untuk user (giliran 0)
    baru = ambil_kartu(jumlah)
    for kartu in baru:
        tangan.append(kartu)
    tangan.sort()
    if giliran == 0:
        print("Kamu mendapat kartu:")
        for kartu in baru:
            print("-", teks_kartu(kartu))


def jumlah_tambahan(angka_aktif):
    # Jumlah kartu hukuman: +2 -> 2, +4 -> 4, selain itu 0
    if angka_aktif in EFEK_KARTU:
        return EFEK_KARTU[angka_aktif]
    else:
        return 0


def teks_kartu(kartu):
    # ("Merah", "5") -> "Merah 5", ("Bebas", "+4") -> "+4 (Bebas)"
    warna, angka = pisah_kartu(kartu)
    if warna == "Bebas":
        return angka + " (Bebas)"
    else:
        return warna + " " + angka


def teks_warna(warna):
    # Teks warna untuk ditampilkan
    return warna


def teks_hasil(status, pesan):
    # Teks hasil akhir dengan hiasan sesuai status ("menang" / "kalah")
    hiasan = ""
    if status in HIASAN_HASIL:
        hiasan = HIASAN_HASIL[status]
    return hiasan + " " + pesan + " " + hiasan
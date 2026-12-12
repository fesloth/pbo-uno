import json
import random
from pathlib import Path

from django.http import JsonResponse

#bagian kia
# baca data dari file JSON yang terpisah (satu folder dengan views.py)
with open(Path(__file__).parent / "data.json", encoding="utf-8") as f:
    data = json.load(f)

warna = data["warna"]
angka = data["angka"]
efek_kartu = data["efek_kartu"]
hiasan_hasil = data["hiasan_hasil"]


def buat_deck():
    deck = [{"warna": w, "nilai": n} for w in warna for n in (*angka, *efek_kartu)]
    random.shuffle(deck)
    return deck


def mulai(request):
    request.session["deck"] = buat_deck()  # deck per pemain, bukan global
    return JsonResponse({"jumlah_kartu": len(request.session["deck"])})



# Bagian Syahla: membuat deck kartu
def buat_deck():
    deck.clear()

    for warna in WARNA:
        for angka in ANGKA:
            deck.append((warna, angka))
        deck.append((warna, "+2"))
    for i in range(4):
        deck.append(("Bebas", "+4"))
        deck.append(("Bebas", "Ganti Warna"))
    kocok_deck()

# Bagian Syahla: mengocok deck
def kocok_deck():
    for i in range(len(deck)):
        j = randint(0, len(deck) - 1)
        sementara = deck[i]
        deck[i] = deck[j]
        deck[j] = sementara

def ambil_satu():
    # Mengambil satu kartu dari deck
    if len(deck) == 0:
        buat_deck()
    else:
        print("Deck masih tersedia")
    kartu = deck.pop()
    return kartu

def ambil_kartu(jumlah=7):
    # Membagikan kartu untuk satu pemain
    hasil = []

    for i in range(jumlah):
        kartu = ambil_satu()
        hasil.append(kartu)
    hasil.sort()
    return hasil

def pisah_kartu(kartu):
    # Memisahkan warna dan angka kartu
    warna = kartu[0]
    angka = kartu[1]
    return warna, angka

def kartu_awal():
    # Memilih kartu awal di meja
    terpilih = None
    while terpilih == None:
        ditemukan = False
        for kartu in deck:
            if kartu[1] in ANGKA:
                terpilih = kartu
                ditemukan = True
            if ditemukan == True:
                terpilih = kartu
        if terpilih == None:
            buat_deck()
        else:
            deck.remove(terpilih)
    return terpilih

# Mengecek kartu yang bisa dimainkan
def kartu_cocok(kartu, warna_aktif, angka_aktif):
    if kartu[0] == warna_aktif or kartu[1] == angka_aktif or kartu[0] == "Bebas":
        cocok = True
    else:
        cocok = False
    return cocok

def daftar_kartu_cocok(tangan, warna_aktif, angka_aktif):
    hasil = []
    for kartu in tangan:
        if kartu_cocok(kartu, warna_aktif, angka_aktif):
            hasil.append(kartu)
        else:
            print("Kartu", kartu)
    return hasil

# Mengecek apakah ada kartu yang bisa dimainkan
def ada_kartu_cocok(tangan, warna_aktif, angka_aktif):
    hasil = daftar_kartu_cocok(tangan, warna_aktif, angka_aktif)

    if len(hasil) > 0:
        return True
    else:
        return False

# bagian kia
def buat_deck():
    # Buat semua kartu (4 warna x angka & efek), lalu kocok
    deck = [{"warna": w, "nilai": n} for w in warna for n in (*angka, *efek_kartu)]
    random.shuffle(deck)
    return deck


def teks_kartu(kartu):
    # Ubah kartu jadi teks, contoh: "🟥 5"
    if kartu["warna"] == "Bebas":
        return kartu["nilai"] + " (Bebas)"
    return kartu["warna"] + " " + kartu["nilai"]


def teks_hasil(status, pesan):
    # Beri hiasan pada pesan, contoh: "* Kamu menang * "
    hiasan = hiasan_hasil.get(status, "")
    return hiasan + " " + pesan + " " + hiasan


def jumlah_tambahan(nilai):
    # Jumlah kartu hukuman: +2 -> 2, +4 -> 4, lainnya -> 0
    return efek_kartu.get(nilai, 0)


def tambah_kartu(tangan, deck, jumlah=1, giliran=-1):
    # Ambil kartu dari deck ke tangan pemain
    baru = [deck.pop() for _ in range(min(jumlah, len(deck)))]
    tangan.extend(baru)
    tangan.sort(key=lambda k: (k["warna"], k["nilai"]))
    # Pesan hanya dibuat untuk pemain (giliran 0)
    if giliran == 0:
        return ["Kamu mendapat kartu:"] + ["- " + teks_kartu(k) for k in baru]
    return []


def mulai(request):
    # Halaman awal: buat deck, bagikan 7 kartu
    deck = buat_deck()
    tangan = []
    pesan = tambah_kartu(tangan, deck, jumlah=7, giliran=0)
    request.session["deck"] = deck  # simpan per pemain
    request.session["tangan"] = tangan
    return JsonResponse({"pesan": pesan, "sisa_deck": len(deck)})
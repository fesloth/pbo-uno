# Gawian Kia
import random

# ===== ARRAY KARTU =====
warna_kartu = ["Merah", "Kuning", "Hijau", "Biru"]
angka_kartu = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

kartu = []
for warna in warna_kartu:
    for angka in angka_kartu:
        kartu.append(warna + " " + angka)   # contoh : Merah 5
    kartu.append(warna + " +2")             # +2 ada pada tiap warna
kartu.append("+4")
kartu.append("Wild")

random.shuffle(kartu)   # kocok kartu
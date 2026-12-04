#kerjaan glorii
import random

warna_kartu = ["Merah", "Kuning", "Hijau", "Biru"]

def pilih_kartu_cpu1(kartu_cpu1, kartu_atas, warna_aktif):
    cocok = []
    for kartu in kartu_cpu1:
        if warna_aktif in kartu or kartu_atas in kartu or "Bebas" in kartu:
            cocok.append(kartu)
    if cocok:
        return random.choice(cocok)
    return None

def pilih_kartu_cpu2(kartu_cpu2, kartu_atas, warna_aktif):
    cocok = []
    for kartu in kartu_cpu2:
        if warna_aktif in kartu or kartu_atas in kartu or "Bebas" in kartu:
            cocok.append(kartu)
    if cocok:
        return random.choice(cocok)
    return None

def pilih_warna_cpu():
    return random.choice(warna_kartu)
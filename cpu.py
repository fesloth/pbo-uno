#kerjaan glorii
from random import randint
import kartu as uno_kartu

def pilih_kartu_cpu(kartu_cpu, warna_aktif, angka_aktif):
    # Memilih acak satu kartu yang cocok, atau None jika tidak ada
    
    bisa_dimainkan = uno_kartu.daftar_kartu_cocok(kartu_cpu, warna_aktif, angka_aktif)
    if len(bisa_dimainkan) > 0:
        return bisa_dimainkan[randint(0, len(bisa_dimainkan) - 1)]
    else:
        return None


def pilih_warna_cpu():
    # Memilih warna acak setelah CPU memainkan kartu Bebas
    return uno_kartu.WARNA[randint(0, len(uno_kartu.WARNA) - 1)]
import platform

# ===== ARRAY KARTU =====
warna_kartu = ["Merah", "Kuning", "Hijau", "Biru"]
kartu = ["Merah", "Kuning", "Hijau", "Biru", "+2", "+4", "Wild"]

# ===== IF ELSE =====
for k in kartu:
    if k in warna_kartu:
        print(k, ": kartu warna")
    elif k == "+2":
        print(k, ": lawan ambil 2 kartu")
    elif k == "+4":
        print(k, ": lawan ambil 4 kartu dan pilih warna")
    elif k == "Wild":
        print(k, ": ganti warna")
    else:
        print(k, ": kartu tidak valid")

print("Nama Komputer\t: ", platform.node())

# Daftar warna kartu
warna = ["Merah", "Kuning", "Hijau", "Biru"]

# Daftar angka kartu
angka = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Membuat kumpulan kartu
kartu = []

for w in warna:
    for a in angka:
        kartu.append(w + " " + str(a))
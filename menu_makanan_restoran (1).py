class Node:
    # Definisi kelas Node untuk merepresentasikan satu item dalam menu.
    def __init__(self, nama):
        # Konstruktor dijalankan saat membuat objek baru.
        # "nama" berisi nama kategori atau menu.
        self.nama = nama  # Simpan nama item ke atribut self.nama.
        self.anak = []  # Siapkan list kosong untuk menyimpan item anak.

    def tambah_anak(self, node):
        # Tambahkan node anak ke daftar anak.
        # Parameter "node" adalah objek Node yang menjadi sub-item.
        self.anak.append(node)  # Masukkan node baru ke dalam self.anak.

    def tampilkan(self, level=0):
        # Tampilkan node saat ini dan sub-itemnya secara rekursif.
        # "level" menentukan indentasi untuk menunjukkan hierarki.
        print("  " * level + self.nama)  # Cetak nama dengan indentasi.
        for a in self.anak:  # Untuk setiap anak di daftar self.anak:
            a.tampilkan(level + 1)  # Panggil tampilkan() pada anak dengan level + 1.

# Menu restoran
# Buat node root untuk menu restoran.
menu = Node("=============== Menu Restoran ===============")

# Buat kategori utama pada menu restoran.
pembuka = Node("Makanan Pembuka")
utama = Node("Makanan Utama")
penutup = Node("Makanan Penutup")

# Tambahkan kategori ke menu restoran.
menu.tambah_anak(pembuka)
menu.tambah_anak(utama)
menu.tambah_anak(penutup)

# Tambahkan item makanan ke kategori pembuka.
pembuka.tambah_anak(Node("- Soup"))
pembuka.tambah_anak(Node("- Salad"))

# Tambahkan item makanan ke kategori utama.
utama.tambah_anak(Node("- Nasi Goreng"))
utama.tambah_anak(Node("- Mie Goreng"))

# Tambahkan item makanan ke kategori penutup.
penutup.tambah_anak(Node("- Es Krim"))
penutup.tambah_anak(Node("- Puding"))

# Tampilkan seluruh menu restoran dalam format hierarki.
menu.tampilkan()
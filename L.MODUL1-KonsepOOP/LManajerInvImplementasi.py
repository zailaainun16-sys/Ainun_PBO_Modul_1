class ManajerInventori:
    def __init__(self):
        self.inventori = {}   # menyimpan: {nama_barang: jumlah}

    # Menambah stok
    def tambah_barang(self, nama, jumlah):
        if jumlah <= 0:
            return "Jumlah harus lebih dari 0"

        if nama in self.inventori:
            self.inventori[nama] += jumlah
        else:
            self.inventori[nama] = jumlah

        return f"Stok '{nama}' bertambah {jumlah}. Total sekarang: {self.inventori[nama]}"

    # Mengurangi stok
    def hapus_barang(self, nama, jumlah):
        if nama not in self.inventori:
            return f"Barang '{nama}' tidak ada dalam inventori"

        if jumlah <= 0:
            return "Jumlah harus lebih dari 0"

        if jumlah > self.inventori[nama]:
            return "Stok tidak cukup untuk dikurangi"

        self.inventori[nama] -= jumlah

        # Jika stok habis, hapus item dari inventori
        if self.inventori[nama] == 0:
            del self.inventori[nama]

        return f"Stok '{nama}' berkurang {jumlah}"

    def lihat_inventori(self):
        return self.inventori if self.inventori else "Inventori kosong"


# Testing
manager = ManajerInventori()
print(manager.tambah_barang("Laptop", 8))
print(manager.tambah_barang("Komputer", 4))
print(manager.hapus_barang("Laptop", 2))
print(manager.lihat_inventori())
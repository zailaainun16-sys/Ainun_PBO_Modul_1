class ManajerInventori:
    def __init__(self):
        # inventori disimpan dalam dictionary: {nama_barang: jumlah}
        self.inventori = {}

    def tambah_barang(self, nama, jumlah):
        if jumlah > 0:
            if nama in self.inventori:
                self.inventori[nama] += jumlah
            else:
                self.inventori[nama] = jumlah
            return f"Barang '{nama}' ditambah {jumlah}. Total: {self.inventori[nama]}"
        return "Jumlah harus positif"

    def hapus_barang(self, nama, jumlah):
        if nama not in self.inventori:
            return f"Barang '{nama}' tidak ditemukan"
        if 0 < jumlah <= self.inventori[nama]:
            self.inventori[nama] -= jumlah
            if self.inventori[nama] == 0:
                del self.inventori[nama]  # hapus jika jumlah 0
            return f"Barang '{nama}' dikurangi {jumlah}"
        return "Jumlah tidak valid atau melebihi stok"

    def lihat_inventori(self):
        if not self.inventori:
            return "Inventori kosong"
        return f"Inventori saat ini: {self.inventori}"


# Testing
manager = ManajerInventori()
print(manager.tambah_barang("Laptop", 8))
print(manager.tambah_barang("Komputer", 4))
print(manager.hapus_barang("Laptop", 2))
print(manager.lihat_inventori())
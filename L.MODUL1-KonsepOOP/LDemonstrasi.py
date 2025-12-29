class ManajerInventori:
    def __init__(self):
        self.inventori = {}

    def tambah_barang(self, nama, jumlah):
        pass  # belum diimplementasikan

    def hapus_barang(self, nama, jumlah):
        pass  # belum diimplementasikan

    def lihat_inventori(self):
        pass  # belum diimplementasikan


# ------------ DEMONSTRASI PENGGUNAAN METHOD ------------

manager = ManajerInventori()

# Memanggil semua method
print("Memanggil tambah_barang():")
manager.tambah_barang("Laptop", 10)

print("\nMemanggil hapus_barang():")
manager.hapus_barang("Laptop", 5)

print("\nMemanggil lihat_inventori():")
manager.lihat_inventori()
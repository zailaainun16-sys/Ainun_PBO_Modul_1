class Kendaraan:
    # Class attribute
    bahan_bakar = "Pertalite"

    # Constructor
    def __init__(self, merk, tahun, warna):
        # Instance attributes
        self.merk = merk
        self.tahun = tahun
        self.warna = warna

    # Method
    def info_kendaraan(self):
        return f"{self.merk} tahun {self.tahun} warna {self.warna}"


# Instansiasi object
kendaraan1 = Kendaraan("Ymaha Filano", 2025, "Pink")
kendaraan2 = Kendaraan("Yamaha Aerox", 2024, "Hitam")

# Output
print(kendaraan1.info_kendaraan())
print(kendaraan2.info_kendaraan())
print(f"Bahan Bakar: {Kendaraan.bahan_bakar}")

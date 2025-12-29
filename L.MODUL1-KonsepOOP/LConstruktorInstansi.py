class Kendaraan:
    # Class attribute
    bahan_bakar = "Pertalite"

    # Constructor
    def __init__(self, merk, tahun):
        # Instance attributes
        self.merk = merk
        self.tahun = tahun


# Membuat object
k1 = Kendaraan("Yamaha Filano", 2025)
k2 = Kendaraan("Yamaha Aerox", 2024)

# Akses instance attribute (bersifat per-object)
print("Instance Attribute:")
print(k1.merk)   # Output: Yamaha filano
print(k2.merk)   # Output: Yamaha Aerox

# Akses class attribute (bersifat milik class, sama untuk semua object)
print("\nClass Attribute:")
print(Kendaraan.bahan_bakar)  # akses via class
print(k1.bahan_bakar)         # akses via object (tetap mengambil dari class)
print(k2.bahan_bakar)
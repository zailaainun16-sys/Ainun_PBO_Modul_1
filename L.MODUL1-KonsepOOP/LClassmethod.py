class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    def perkenalan(self):
        return f"Halo, saya Dosen bernama {self.nama} dengan NIDN {self.nidn}"

    def ajar_mata_kuliah(self, mata_kuliah):
        return f"{self.nama} sedang mengajar mata kuliah {mata_kuliah}"


# Pembuatan object
dsn1 = Dosen("Rachmah Agus Putri", "123456")

# Pemanggilan method
print(dsn1.perkenalan())
print(dsn1.ajar_mata_kuliah("Pemrograman berorientasi Data"))

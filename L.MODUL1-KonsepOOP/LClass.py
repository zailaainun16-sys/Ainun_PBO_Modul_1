class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    def perkenalan(self):
        return f"Halo, saya Dosen bernama {self.nama} dengan NIDN {self.nidn}"


# Pembuatan object
dsn1 = Dosen("Rachmah Agus Putri", "123456")

print(dsn1.perkenalan())

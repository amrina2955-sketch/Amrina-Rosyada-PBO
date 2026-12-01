class RekeningBank:
    def __init__(self, nama, saldo):
        self.nama = nama
        self.__saldo = saldo


akun_budi = RekeningBank("Budi", 100000)

print(f"Nama: {akun_budi.nama}")
class RekeningBank:
    def __init__(self, nama, saldo):
        self.nama = nama
        self.__saldo = saldo


akun_budi = RekeningBank("Budi", 1000000)

try:
    print(akun_budi.saldo)
except AttributeError:
    print("ERROR: saldo bersifat private dan tidak dapat diakses dari luar kelas")

try:
    print(akun_budi.__saldo)
except AttributeError:
    print("ERROR: saldo bersifat private dan tidak dapat diakses dari luar kelas")
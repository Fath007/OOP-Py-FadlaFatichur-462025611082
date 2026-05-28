class mahasiswa:
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim

    def info(self):
        return f"Nama: {self.nama}, NIM: {self.nim}"

class matkuliah(mahasiswa):
    def __init__(self, nama, nim, matkul):
        super().__init__(nama, nim)
        self.matkul = matkul

    def info(self):
        return f"{super().info()}, Mata Kuliah: {self.matkul}"

class KHS(matkuliah):
    def __init__(self, nama, nim, matkul, nilai):
        super().__init__(nama, nim, matkul)
        self.nilai = nilai

    def info(self):
        return f"{super().info()}, Nilai: {self.nilai}"
    
# Contoh penggunaan
mhs1 = KHS("Andi", "12345", "Matematika", "A")
print(mhs1.info())
mhs2 = KHS("Budi", "67890", "Fisika", "B")
print(mhs2.info())
mhs3 = KHS("Citra", "54321", "Kimia", "A-")
print(mhs3.info())
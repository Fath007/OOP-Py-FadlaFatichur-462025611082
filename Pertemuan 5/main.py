class PenitipanBarang:
    def __init__(self, nama, jumlah_barang, berat_awal):
        self.nama_pemilik = nama
        self.jumlah_barang = jumlah_barang
        self.berat = berat_awal  
        
    def info(self):
        print(f"Nama Pemilik: {self.nama_pemilik}")
        print(f"Jumlah Barang: {self.jumlah_barang} item")
        print(f"Total Berat Saat Ini: {self.berat} kg")

    def titip_barang(self, jumlah, berat_tambahan):
        if jumlah <= 0 or berat_tambahan <= 0:
            print("Jumlah barang dan berat tambahan harus lebih besar dari 0.")
            return
        
        self.jumlah_barang += jumlah
        self.berat += berat_tambahan  
        print(f"Berhasil menitipkan {jumlah} barang (+{berat_tambahan} kg).")
        print(f"Total barang sekarang: {self.jumlah_barang} item, Total berat: {self.berat} kg")

    def ambil_barang(self, jumlah, berat_pengurangan):
        if jumlah <= 0 or berat_pengurangan <= 0:
            print("Jumlah barang dan berat yang diambil harus lebih besar dari 0.")
            return
        if jumlah > self.jumlah_barang or berat_pengurangan > self.berat:
            print("Gagal mengambil! Jumlah atau berat barang di loker tidak mencukupi.")
        else:
            self.jumlah_barang -= jumlah
            self.berat -= berat_pengurangan  
            print(f"Berhasil mengambil {jumlah} barang (-{berat_pengurangan} kg).")
            print(f"Sisa barang: {self.jumlah_barang} item, Sisa berat: {self.berat} kg")

Barangnya_budi = PenitipanBarang("Budi", 5, 10)

Barangnya_budi.info()

print("-" * 40)

Barangnya_budi.titip_barang(2, 4)

print("-" * 40)

Barangnya_budi.ambil_barang(3, 5)

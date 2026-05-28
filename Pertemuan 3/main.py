class rumah_megah:
    nama = ""
    bagian = ""

    def fasilitas(self):
        print("rumah memiliki fasilitas yang lengkap")

    def ruangan(self):
        print(f"rumah {self.nama} memiliki bagian {self.bagian}")
        
    @staticmethod
    def lokasi_rumah(lokasi):
        print(f"rumah memiliki bangunan yang megah yang terletak di {lokasi}")

rumahku = rumah_megah()

rumahku.nama = "Rumah Keluarga Besar"
rumahku.bagian = "ruang tamu, 5 kamar tidur, dapur, garasi yang luas, kolam renang"

rumahku.fasilitas()
rumahku.ruangan()
rumahku.lokasi_rumah("Komplek Perumahan Indah, Blok A No. 5 Bekasi Timur")
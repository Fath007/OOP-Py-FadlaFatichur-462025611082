class Kucing:
    nama = ""
    jenis = ""
    warna = ""

    def lihatlah_kucingku(self):
        print(f"inilah kucing saya {self.nama}, berbagai_jenisnya {self.jenis}, warnanya_beragam {self.warna}") 

kucing1 = Kucing()
kucing1.nama = "Rachel"
kucing1.jenis = "munchkin"
kucing1.warna = "coklat"
kucing1.lihatlah_kucingku()

kucing2 = Kucing()
kucing2.nama = "Roy"
kucing2.jenis = "persia"
kucing2.warna = "putih"
kucing2.lihatlah_kucingku()


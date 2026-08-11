# ==============================================================
# SISTEM ADMINISTRASI KOST-AN PUTRI
# Tugas PBO - Dengan 4 Pilar OOP
# ==============================================================
from abc import ABC, abstractmethod
import mysql.connector
from mysql.connector import Error
from datetime import date

class DataDasar(ABC):
    @abstractmethod
    def tambah(self):
        pass

    @abstractmethod
    def tampilkan_info(self):
        pass


class HubungDB:
    __host = "localhost"
    __user = "root"
    __pass = "768050"
    __db = "db_administrasi_kost_putri"

    def konek(self):
        try:
            return mysql.connector.connect(
                host=self.__host,
                user=self.__user,
                password=self.__pass,
                database=self.__db
            )
        except Error as e:
            print(f"Gagal konek ke database: {e}")
            return None


class Kamar(DataDasar):
    def __init__(self, no="", harga=0):
        self.__no = no
        self.__harga = harga
        self.db = HubungDB()

    def simpan(self):
        conn = self.db.konek()
        if conn is None:
            return
        try:
            kur = conn.cursor()
            kur.execute(
                "INSERT INTO kamar (no_kamar, harga_sewa, status_kamar) VALUES (%s,%s,'Tersedia')",
                (self.__no, self.__harga)
            )
            conn.commit()
            print("Kamar Tersimpan")
        except Error as e:
            print(f"Gagal menyimpan kamar: {e}")
        finally:
            conn.close()

    def lihat(self):
        conn = self.db.konek()
        if conn is None:
            return
        try:
            kur = conn.cursor()
            kur.execute("SELECT * FROM kamar")
            dt = kur.fetchall()
            print("\n===== DATA KAMAR =====")
            print(f"{'No Kamar':<10} {'Harga Sewa':<15} {'Status'}")
            print("-" * 40)
            for x in dt:
                print(f"{x[0]:<10} Rp{x[1]:<13,} {x[2]}")
        except Error as e:
            print(f"Gagal mengambil data kamar: {e}")
        finally:
            conn.close()

    # Implementasi kontrak abstrak DataDasar
    def tambah(self):
        self.simpan()

    def tampilkan_info(self):
        self.lihat()


class KamarPutri(Kamar):
    def __init__(self, no="", harga=0, lantai="", fasilitas=""):
        super().__init__(no, harga)
        self.__lantai = lantai
        self.__fasilitas = fasilitas

    def simpan(self):
        super().simpan()
        conn = self.db.konek()
        if conn is None:
            return
        try:
            kur = conn.cursor()
            kur.execute(
                "INSERT INTO kamar_putri (no_kamar, lantai, fasilitas) VALUES (%s,%s,%s)",
                (self._Kamar__no, self.__lantai, self.__fasilitas)
            )
            conn.commit()
            print("Detail Kamar Putri Tersimpan")
        except Error as e:
            print(f"Gagal menyimpan detail kamar putri: {e}")
        finally:
            conn.close()

    def lihat(self):
        conn = self.db.konek()
        if conn is None:
            return
        try:
            kur = conn.cursor()
            kur.execute("""
                SELECT k.no_kamar, k.harga_sewa, k.status_kamar, p.lantai, p.fasilitas
                FROM kamar k
                JOIN kamar_putri p ON k.no_kamar = p.no_kamar
            """)
            dt = kur.fetchall()
            print("\n===== DATA KAMAR PUTRI =====")
            print(f"{'No':<8} {'Harga':<12} {'Status':<10} {'Lantai':<10} {'Fasilitas'}")
            print("-" * 80)
            for x in dt:
                print(f"{x[0]:<8} Rp{x[1]:<10,} {x[2]:<10} {x[3]:<10} {x[4]}")
        except Error as e:
            print(f"❌ Gagal mengambil data kamar putri: {e}")
        finally:
            conn.close()


    def tambah(self):
        self.simpan()

    def tampilkan_info(self):
        self.lihat()


class Penghuni(DataDasar):
    def __init__(self, id_="", nama="", kmr="", hp="", tgl=""):
        self.__id = id_
        self.__nama = nama
        self.__kmr = kmr
        self.__hp = hp
        self.__tgl = tgl
        self.db = HubungDB()

    def simpan(self):
        conn = self.db.konek()
        if conn is None:
            return
        try:
            kur = conn.cursor()
            kur.execute(
                "INSERT INTO penghuni (nomor_identitas, nama_lengkap, kontak, no_kamar, tanggal_masuk) "
                "VALUES (%s,%s,%s,%s,%s)",
                (self.__id, self.__nama, self.__hp, self.__kmr, self.__tgl)
            )
            kur.execute(
                "UPDATE kamar SET status_kamar='Terisi' WHERE no_kamar=%s",
                (self.__kmr,)
            )
            conn.commit()
            print("Penghuni Tersimpan")
        except Error as e:
            print(f"Gagal menyimpan penghuni: {e}")
        finally:
            conn.close()

    def lihat(self):
        conn = self.db.konek()
        if conn is None:
            return
        try:
            kur = conn.cursor()
            kur.execute("SELECT * FROM penghuni")
            dt = kur.fetchall()
            print("\n===== DATA PENGHUNI =====")
            print(f"{'No Identitas':<15} {'Nama':<20} {'Kamar':<8} {'Kontak':<15} {'Tgl Masuk'}")
            print("-" * 75)
            for x in dt:
                print(f"{x[0]:<15} {x[1]:<20} {x[3]:<8} {x[2]:<15} {x[4]}")
        except Error as e:
            print(f"Gagal mengambil data penghuni: {e}")
        finally:
            conn.close()

    def tambah(self):
        self.simpan()

    def tampilkan_info(self):
        self.lihat()


class Bayar(DataDasar):
    def __init__(self, idp="", nama="", bln="", jml=0, telat=0):
        self.__idp = idp
        self.__nama = nama
        self.__bln = bln
        self.__jml = jml
        self.__telat = telat
        self.db = HubungDB()

    def hitung_denda(self):
        if self.__telat <= 0:
            return 0, "Tepat Waktu"
        elif self.__telat <= 7:
            denda = self.__jml * 0.05
            return denda, f"Telat {self.__telat} Hari - Denda 5%"
        else:
            denda = self.__jml * 0.10
            return denda, f"Telat {self.__telat} Hari - Denda 10%"

    def simpan(self):
        denda, ket = self.hitung_denda()
        total = self.__jml + denda
        conn = self.db.konek()
        if conn is None:
            return
        try:
            kur = conn.cursor()
            kur.execute(
                "INSERT INTO pembayaran "
                "(nomor_identitas, nama_penghuni, bulan_tahun, jumlah_bayar, tanggal_bayar, status_pembayaran, keterangan_denda) "
                "VALUES (%s,%s,%s,%s,%s,'Lunas',%s)",
                (self.__idp, self.__nama, self.__bln, total, date.today(), ket)
            )
            conn.commit()
            print(f"Bayar Dicatat | Total: Rp{total:,.0f} | {ket}")
        except Error as e:
            print(f"Gagal mencatat pembayaran: {e}")
        finally:
            conn.close()

    def lihat(self):
        conn = self.db.konek()
        if conn is None:
            return
        try:
            kur = conn.cursor()
            kur.execute("SELECT * FROM pembayaran ORDER BY tanggal_bayar DESC")
            dt = kur.fetchall()
            print("\n===== RIWAYAT PEMBAYARAN =====")
            print(f"{'ID':<6} {'Nama':<20} {'Periode':<15} {'Total Bayar':<15} {'Keterangan'}")
            print("-" * 90)
            for x in dt:
                print(f"{x[0]:<6} {x[2]:<20} {x[3]:<15} Rp{x[4]:<13,.0f} {x[7]}")
        except Error as e:
            print(f"Gagal mengambil riwayat pembayaran: {e}")
        finally:
            conn.close()

    def tambah(self):
        self.simpan()

    def tampilkan_info(self):
        self.lihat()


def menu():
    while True:
        print("\n" + "=" * 40)
        print("SISTEM ADMINISTRASI KOST-AN PUTRI")
        print("=" * 40)
        print("1. Lihat Data Kamar")
        print("2. Lihat Data Penghuni")
        print("3. Lihat Riwayat Pembayaran")
        print("4. Tambah Kamar Putri Baru")
        print("5. Tambah Penghuni Baru")
        print("6. Catat Pembayaran Sewa")
        print("7. Keluar Program")

        p = input("Pilih Menu [1-7]: ").strip()

        if p == "1":
            KamarPutri().tampilkan_info()
        elif p == "2":
            Penghuni().tampilkan_info()
        elif p == "3":
            Bayar().tampilkan_info()
        elif p == "4":
            nok = input("No Kamar : ")
            hrg = int(input("Harga Sewa : "))
            lnt = input("Lantai : ")
            fsl = input("Fasilitas : ")
            KamarPutri(nok, hrg, lnt, fsl).tambah()
        elif p == "5":
            idp = input("No Identitas : ")
            nm = input("Nama Lengkap : ")
            kmr = input("No Kamar : ")
            hp = input("No Telepon : ")
            tgl = input("Tanggal Masuk (YYYY-MM-DD) : ")
            Penghuni(idp, nm, kmr, hp, tgl).tambah()
        elif p == "6":
            idp = input("No Identitas Penghuni : ")
            nm = input("Nama Penghuni : ")
            bln = input("Periode Sewa : ")
            jml = int(input("Jumlah Bayar : "))
            tlt = int(input("Telat berapa hari? (0 jika tepat waktu) : "))
            Bayar(idp, nm, bln, jml, tlt).tambah()
        elif p == "7":
            print("Terima kasih, Program Selesai.")
            break
        else:
            print("Pilihan tidak valid!")


# ==============================================================
# TITIK MASUK PROGRAM
# ==============================================================
if __name__ == "__main__":
    try:
        menu()
    except Exception as e:
        import traceback
        traceback.print_exc()
        input("\nTerjadi error di atas. Tekan Enter untuk keluar...")
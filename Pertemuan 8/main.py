# ==============================================
# Tugas Pertemuan 8 - Exception Handling
# Skenario: Validasi Nilai Mahasiswa
# ==============================================

class NilaiError(Exception):
    """Khusus untuk error jika nilai tidak sesuai aturan (0-100)"""
    pass


class Mahasiswa:
    def __init__(self, nama):
        self.nama = nama
        self.nilai = 0

    def masukkan_nilai(self, nilai_input):
        if nilai_input < 0 or nilai_input > 100:
            raise NilaiError(f"Nilai {nilai_input} tidak valid! Harus di antara 0 - 100.")
        self.nilai = nilai_input
        print(f"✅ Nilai berhasil disimpan: {self.nilai}")


if __name__ == "__main__":
    print("=== Program Input Nilai Mahasiswa ===")
    nama_mhs = input("Masukkan nama mahasiswa: ")
    mhs = Mahasiswa(nama_mhs)

    try:
        nilai = int(input("Masukkan nilai mahasiswa (0-100): "))
        mhs.masukkan_nilai(nilai)

    except ValueError:
        print("Error: Kamu harus memasukkan angka!")

    except NilaiError as e:
        print(f"Error: {e}")

    finally:
        print("Proses pemeriksaan nilai telah selesai dilakukan.")
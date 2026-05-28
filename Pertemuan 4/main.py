class Gadget:
    def __init__(self, nama, harga, spek_ram):
        self.nama = nama
        self.harga = harga
        self.ram = spek_ram
        
    def __str__(self):
        return f"HP {self.nama} (RAM: {self.ram}) - Harga: Rp{self.harga:,}"
    
    def __eq__(self, other):
        if isinstance(other, Gadget):
            return self.harga == other.harga
        return False
    
    def __lt__(self, other):
        if isinstance(other, Gadget):
            return self.harga < other.harga
        return False  
        
    def __gt__(self, other):
        if isinstance(other, Gadget):
            return self.harga > other.harga
        return False

# Membuat objek
hp1 = Gadget("Samssung s25", 7000000, "512GB")
hp2 = Gadget("Oppo Reno 14", 6000000, "256GB")
hp3 = Gadget("Iphone 13 Pro", 5000000, "128GB")

# Cetak info
print(hp1)
print(hp2)
print(hp3)

print("-" * 50)
print("--- HASIL PERBANDINGAN STRUKTUR HARGA ---")

print(f"Apakah harga {hp2.nama} sama dengan {hp3.nama}?")
print(hp2 == hp3)  

print(f"\nApakah {hp3.nama} lebih murah dari {hp2.nama}?")
print(hp3 < hp2)  

print(f"\nApakah {hp2.nama} lebih mahal dari {hp1.nama}?")
print(hp2 > hp1)    
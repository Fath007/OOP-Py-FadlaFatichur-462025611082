class Guru: 
    def __init__(self, nama: str):
        self.nama = nama

    def mengajar(self):
        print(f"{self.nama} sedang mengajar di kelas.")

class Guru_Matematika(Guru):
    def mengajar(self):
        print(f"Guru Matematika {self.nama} sedang mengajar rumus-rumus matematika.")

class Guru_Bahasa(Guru):
    def mengajar(self):
        print(f"Guru Bahasa {self.nama} sedang mengajar tata bahasa dan sastra.")           

def simulasikan_mengajar(guru):  
    guru.mengajar()

guru_umum = Guru("Pak Joko") 
guru_mtk = Guru_Matematika("Bu Sari")
guru_bhs = Guru_Bahasa("Pak Budi")

print("--- Simulasi Mengajar (Dengan Polymorphism) ---")
simulasikan_mengajar(guru_umum)  
simulasikan_mengajar(guru_mtk)    
simulasikan_mengajar(guru_bhs)   
                    
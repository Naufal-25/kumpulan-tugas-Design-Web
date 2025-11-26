#class
class Dosen():
    def __init__(self, name, nidn, matkul):
        self.name = name
        self.nidn = nidn
        self.matkul = matkul
        
    def info(self):
        print("="*20)
        print(f"Nama        : {self.name}")
        print(f"NIDN        : {self.nidn}")
        print(f"Mata Kuliah : {self.matkul}")
        print("="*20)

    def update_mata_kuliah(self, mk_baru):
        print("="*20)
        print(f"Mata kuliah {self.matkul} yang diampu oleh dosen {self.name} diubah menjadi {mk_baru}")
        print("="*20)
        self.matkul=mk_baru

#data
dosen1=Dosen("Ahmad", "01001011", "Pemrograman")
dosen2=Dosen("Budi", "01111001", "Basis Data")
dosen3=Dosen("Cakra", "01010011", "Multimedia")


print("\n=+=+=LIST DOSEN=+=+=")
dosen1.info()
dosen2.info()
dosen3.info()

print("\n=+=+=UBAH MATA KULIAH=+=+=")
dosen1.update_mata_kuliah("Sistem Operasi")

print("\n=+=+=LIST DOSEN=+=+=")
dosen1.info()
dosen2.info()
dosen3.info()
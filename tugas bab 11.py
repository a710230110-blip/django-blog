class Orang:
    def __init__(self, nama, umur):
        self.nama, self.umur = nama, umur
    
    def kenalan(self):
        print(f"Halo, namaku {self.nama}, umurku {self.umur}")


class Mahasiswa(Orang):
    def __init__(self, nama, umur, universitas):
        super().__init__(nama, umur)
        self.universitas = universitas
    
    def kenalan(self):
        print(f"Halo, namaku {self.nama}, umurku {self.umur} dan aku kuliah di {self.universitas}")


class Pekerja(Orang):
    def __init__(self, nama, umur, tempatKerja):
        super().__init__(nama, umur)
        self.tempatKerja = tempatKerja
    
    def kenalan(self):
        print(f"Halo, namaku {self.nama}, umurku {self.umur} dan aku kerja di {self.tempatKerja}")


# Object dan pemanggilan
Orang("Nabil", 25).kenalan()
Mahasiswa("Surya", 20, "UMS").kenalan()
Pekerja("Wijaya", 30, "Tech Corp").kenalan()
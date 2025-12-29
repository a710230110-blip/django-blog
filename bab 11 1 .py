class Car:
    def _init_(self, merk, model, tahun):
    self.merk = merk
self.model = model
self.tahun = tahun
self.odometer = 0

def keterangan(self):
    print(f"Mobil baru saya {self.merk} {self.model} tahun {s
elf.tahun} kilometernya masih {self.odometer}")


class ElectricCar(Car):
    def _init_(self, merk, model, tahun, baterai):
    super()._init_(merk, model, tahun)
self.baterai = baterai

def daya(self):
    print(f"Mobil ini memiliki daya {self.baterai} -kWh")


teslaku = ElectricCar('tesla', 'model X', 2022, 7500)
print(teslaku.daya())
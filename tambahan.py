class karyawan :
    def _init_(self, nama, jabatan, gaji:int) :
        self.nama = nama
        self.jabatan = jabatan
        self.gaji = gaji

    def tampilkanInfo(self) :
     return f"Nama : {self.nama}\nJabatan : {self.jabatan}\nGaji : {self.gaji}"

    def naikkan_gaji(self, tambah) :
     self.gaji += tambah

try :
    nama = input("Isikan Nama :")
    jabatan = input("Isikan Jabatan :")
    gaji = int(input("Isikan Gaji :"))

    karyawan1 = karyawan(nama=nama, gaji=gaji, jabatan=jabatan)

    print(karyawan1.tampilkanInfo())
    print(karyawan1.gaji)
    print("Gaji Setelah Ditambah")
    karyawan1.naikkan_gaji(200000)
    print(karyawan1.gaji)
except ValueError :
    print("Nilai gaji harus berupa angka")
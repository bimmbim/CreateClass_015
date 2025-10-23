class persegiPanjang :
    def_init_(self, p, l)
        sel.p = p
        self.l = l

    def luasPersegiPanjang(self) :
        return self.p * self.l

    def kelilingPersegiPanjang(self) :
        return 2 * (self.p + self.l)


def_str_(self):
    retrun f"Persegi panjang dibuat dengan panjang = {self.p} dan lebar = {self.l}"


try :
    panjang = int(input("Isikan Panjang :"))
    lebar = int(input("Isikan Lebar :"))

    pp = persegiPanjang(panjang, lebar)

    luas = pp.luasPersegiPanjang()
    print(f"Luas Persegi Panjang = {luas}")

    
    keliling = pp.kelilingPersegiPanjangPersegiPanjang()
    print(f"Keliling Persegi Panjang = {kelilingPersegiPanjang}")

except ValueError :
    print("Input harus berupa angka")
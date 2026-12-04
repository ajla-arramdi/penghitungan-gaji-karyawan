# def hitung_bonus(gaji, persen):
#     return gaji * persen / 100


# print (hitung_bonus(5000000, 10))


# ====================


# class karyawan:
#     def hitung_bonus(gaji, persen):
#         return gaji * persen / 100

# print(karyawan.hitung_bonus(5000000, 10))


# =======================

# class karyawan:
#     def hitung_bonus(self, gaji, persen):
#         return gaji * persen / 100

# k = karyawan()
# print(k.hitung_bonus(5000000, 10))


# =========================

# class karyawan:
#     def hitung_bonus(self, gaji, persen):
#         return gaji * persen / 100

#     def total_gaji(self, gaji, persen):
#         return gaji + self.hitung_bonus(gaji, persen)

# k = karyawan()
# print(k.total_gaji(5000000, 10))

# =============================
# tanpa construktor

# class Karyawan:
#     pass

# karyawan1 = Karyawan()

# karyawan1.nama = "jatek"
# karyawan1.divisi ="ceo"

# print(karyawan1.nama)
# print(karyawan1.divisi)

# ================================
# dengan construktor

# class Karyawan:
#     def __init__(self, nama, divisi, gaji):
#         self.nama = nama
#         self.divisi = divisi
#         self.gaji = gaji

#     def data(self):
#         print(f"{self.nama}, dari divisi {self.divisi}, dengan gaji {self.gaji}")

# karyawan1 = Karyawan("jatek", "ceo", 100000000)
# karyawan2 = Karyawan("odon", "admin", 5000)
# karyawan3 = Karyawan("upik", "mzrketing", 9000)
# karyawan1.data() 
# karyawan2.data()
# karyawan3.data()

# ==================================
# class Karyawan:
#     def __init__(self, nama, divisi, gaji):
#         self.nama = nama
#         self.divisi = divisi
#         self.gaji = gaji


#     def absen(self):
#         print(f"{self.nama} dari divisi {self.divisi} sudah absen")


#     def naikgaji(self, jumlah):
#         self.gaji += jumlah
#         print(f"{self.nama} mendapatkan gaji tambahan {jumlah:,}. gajinya skrng {self.gaji}")

#     def cuti(self, hari):
#         print(f"mengambil cuti selama {hari} hari.")


# class slipgaji:
#     def __init__ (self, karyawan, bulan):
#         self.karyawan = karyawan
#         self.bulan = bulan

#     def cetak(self):
#         k =  self.karyawan
#         print(f"slip gaji {self.bulan} - {k.nama} ({k.divisi}): Rp. {k.gaji:,}")


# # 3 object
# jatek = Karyawan("jatek", "ceo", 10000000)
# unta = Karyawan("unta", "ob", 5000)
# malik = Karyawan("malik", "admin", 2000000)

# # method
# jatek.absen()
# unta.cuti(2)

# # objek slipgaji berinteraksi dengan karyawan
# slip_november = slipgaji(jatek, "november")
# slip_november.cetak()

# jatek.naikgaji(5000000)

# slip_desember = slipgaji(jatek, "desember")
# slip_desember.cetak()

# ===========================
# inheritance

class Karyawan:
    def __init__(self, nama, divisi, gaji):
        self.nama = nama
        self.divisi = divisi
        self.gaji = gaji

    def absen(self):
        print(f"{self.nama} dari divisi {self.divisi} sudah absen")

    def cuti(self, hari):
        print(f"mengambil cuti selama {hari} hari.")

    def hitunggaji(self):
        return self.gaji


    # kelas turunan
class manager(Karyawan):
    def __init__ (self,nama,divisi, gaji, jumlah_staf):
        super().__init__(nama, divisi, gaji)
        self.jumlah_staf = jumlah_staf

    def pimpinantim(self):
        print(f"{self.nama} mempin team {self.jumlah_staf} orang di tim {self.divisi}.")

    def hitunggaji(self):
        return self.gaji + 5000000

class staf(Karyawan):
    def tugas(self):
        print(f"{self.nama} mengerjakan tugas sesuai jobdesc.")

jatek =  manager("jatek", "ceo", 15000000, 3)
udin = staf("udin", "hrd", 6000000)
sari = Karyawan("sari", "ob", 5000000)

jatek.absen()
jatek.pimpinantim()
print("tunjangan + gaji pokok: ", jatek.hitunggaji)

sari.cuti(2)


#     =======================
#     # tanpa enkapsulasi
class Karyawan:
    def __init__(self, nama, divisi, gaji):
        self.nama = nama
        self.divisi = divisi
        self.gaji = gaji

jatek = Karyawan("jatek", "ceo", 15000000)
jtek.gaji = 100000
print(jatek.gaji)

==========================
dengan engkapsulasi
class Karyawan:
    def __init__(self, nama, divisi, gaji):
        self.nama = nama
        self.divisi = divisi
        self.gaji = gaji

    def get_gaji(self):
        return self. __gaji

    def set_gaji(self, gaji_baru):
        if gaji_baru>0:
            self.__gaji = gaji_baru
        else:
            print("gaji harus lebih dari 0")

    def data_gaji(self, jumlah):
        if jumlah>0:
            self.__gaji =  self.gaji + jumlaj
jatek = Karyawan("jatek", "ceo", 5000000)
print(jatek.get_gaji())
jatek.set_gaji(1000000)
print(jatek.get_gaji())
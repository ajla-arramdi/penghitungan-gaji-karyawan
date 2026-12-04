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

class karyawan:
    def hitung_bonus(self, gaji, persen):
        return gaji * persen / 100

    def total_gaji(self, gaji, persen):
        return gaji + self.hitung_bonus(gaji, persen)

k = karyawan()
print(k.total_gaji(5000000, 10))
# def salam():
#     print("welcome bre !")
# salam()

# def rata_rata_nilai():
#     data = [80, 90, 60]
#     print(sum(data) / len(data))

# rata_rata_nilai()

# def salam(nama):
#     print(f"halo, {nama}")

# salam("smith")

# def rata1(data):
#     print(sum(data) / len(data))

# rata1([90, 80, 60])
# rata1([85, 54])

# docstring

# def salam(nama):
#     """mengembalikan kalimat sapaan atau salam berdasarkan berdasarkan parameters"""
#     print(f"halo, {nama}")

# salam("smith")
# print(salam.__doc__)

# def tambah(a,b):
#     print(a+b)

# x = tambah(7,1)
# print(x)

# rturn
# def tambah(a,b):
#     return a+b

# x = tambah(7,1)
# print(x)
# print(x * 2)

# def luas_prsgi(sisi):
#     return sisi * sisi

# luas_prsgi(5)

# def rata1(data):
#     return(sum(data) / len(data))

# hasil = rata1([75,80,50])

# print(hasil)
# if hasil >= 75:
#     print("lulus")
# else:
#     print("tidak lulus")

# def operasi(a, b):
#     return a+b, a-b, a*b

# tambah, kurang, kali = operasi(10, 5)

# print("hasil dari tambah: ", tambah)
# print("hasil dari kurang: ", kurang)
# print("hasil dari kali: ", kali)

# def input_data():
#     return int(input("masukan data: "))

# def hitung(x):
#     return x + 2

# def tampilkan(nilai):
#     print("hasil: ", nilai)

# bilangan = input_data()
# hasil = hitung(bilangan)
# tampilkan(hasil)

# KEYWORD ARGUMENTED
def biodata(nama, usia, asal):
    print("nama:", nama)
    print("usia:", usia)
    print("asal daerah:", asal)

biodata("robert", 19, "JAKARTA")
biodata(nama="smith", asal="SURABAYA", usia=1)
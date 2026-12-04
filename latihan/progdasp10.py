# try:
#     angka = 5
#     angka2 = "10"
#     hasil = angka + angka2
# except TypeError as e:
#     print("terjaddi kesalahan typedata: ", e)


# x = int(input("angka: "))
# print("angka: ", x)

# try:
#     x = int(input("angka: "))
#     print("angka: ", x)
# except ValueError:
#     print("input harus angka!")

# angka = int("3")
# hasil = angka + 4
# print(hasil)

# angka = int(float("3.14"))
# print(angka)

data = ["10", "20", "abc", "40"]
total = 0
for d in data:
    try:
        total+= int (d)
    except ValueError:
    print(f"data '{d}' dilewati karna bukan angka bre")
print(total)

data = ["10", "20", "abc", "40"]
total = 0
try:
    for d in data:
        total+= int (d)
except ValueError:
    print("ada data yg bukan angka bre")
   
if x = 5:
    print("lima")

def hitung(a,b):
    hasil = a+ b
    print("hasil", hasil)

try:
    a= int(input("bilangan1: "))
    b = int(input("bilangan2: "))
    print("hasil: ", a/b)
except ValueError:
    print("inputan harus angka")
except ZeroDivisionError:
    print(angka tidak bisa dibagi nol bre)

try:
    x = int(input("bilangan: ")) + "10"
    except (ValueError, TypeError) as e:
        print("ada kesalahan input: ", e)

try: 
    x = int(input("bilangan: "))
    except ValueError:
        print("input harus angka")
    else:
        print
        ("data valid, yaitu: ",x)
    finally:
        print("program selesai")


umur = -20
if umur < 0:
    raise ValueError("umur tidak boleh negatif")

def tambah(a,b):
    if not isintance(a,int) or not isintance(b, int):
        raise TypeError("parameter harus berupa bilangan interger")
    return a+b
print(tambah("10, 20"))


pendapatan_toko = 0

def transaksi(harga1, harga2, harga3):
    global pendapatan_toko

    try:
        if not all(isintance(h,(int,float)) for h in [harga1, harga2, harga3]):
            raise TypeError(harga harus angka semua)

        total_belanja = harga1+harga2+harga3
        print("total belanja pelanggan= ", total_belanja)

        pendapatan_toko += total_belanja
    except TypeError as e:
        print("error", e)
    finally:
        print("transaksi dirposes \n")

    transaksi(5000, 2000, 7000)
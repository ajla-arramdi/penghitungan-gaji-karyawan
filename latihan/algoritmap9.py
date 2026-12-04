# matriks_a = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]

# matriks_b = [
#     [9,8,7],
#     [6,5,4],
#     [3,2,1]
# ]

# hasil =[
#     [0,0,0],
#     [0,0,0],
#     [0,0,0]
# ]

# for i in range(3):
#     for j in range(3):
#         hasil[i][j] = matriks_a[i][j] + matriks_b[i][j]

# print ("matriks a: ")
# for baris in matriks_a:
#     print(baris)

# print ("matriks b: ")
# for baaris in matriks_b:
#     print(baris)

# print ("hasil penjumlahan matriks a + b adalah : ")
# for baris in hasil:
#     print(baris)

# nilai = [1,2,3,4]


# for i in range(len(nilai)):
#     nilai[i]= 2*i+1
#     print(nilai[i])





# ("=====LAT 1=====")

# matriks = [
#     [0,0,0,0],
#     [0,0,0,0],
#     [0,0,0,0],
#     [0,0,0,0]
# ]

# for i in range(4):
#     for j in range(4):

#         if i <= j:
#             matriks[i][j] = j + 1
#         else:
#             matriks[i][j] = 0

# for i in range(4):
#     print(matriks[i])



# ("=====LAT 2=====")

# matriks = [
#     [0,0,0,0],
#     [0,0,0,0],
#     [0,0,0,0],
#     [0,0,0,0]
# ]

# for i in range(4):
#     for j in range(4):

#         if i < j:
#             matriks[i][j] = 0
#         else:
#             matriks[i][j] = i + 1

# for i in range(4):
#     print(matriks[i])



("=====lat 3=====")

matriks = [
    [0,0,0,0],
    [0,0,0,0],
    [0,0,0,0],
    [0,0,0,0]
]

for i in range(4):
    for j in range(4):

        if i == j:
            matriks[i][j] = i = 1
        else:
            matriks[i][j] = 0

for i in range(4):
    print(matriks[i])
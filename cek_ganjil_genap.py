'''
- Buat program untuk menerima input rentang angka `angka awal` dan `angka terakhir` kemudian dari rentang angka tersebut tentukan setiap angka tersebut genap atau ganjil
- Mirip dengan program pertama, tapi gunakan untuk menentukan bilangan prima
'''

angka_awal = int(input("Masukkan angka awal: "))
angka_akhir = int(input("Masukkan angka terakhir: "))

if (angka_awal > angka_akhir):
    print("Maksudnya apa bang? :)")

for i in range(angka_awal, angka_akhir + 1):
    if i % 2 == 0:
        print("Angka " + str(i) + " adalah GENAP")
    else:
        print("Angka " + str(i) + " adalah GANJIL")

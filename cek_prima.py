def is_prime(n):
    if n < 2:  # bilangan < 2 bukan prima
        return False
    for i in range(2, int(n**0.5) + 1):  # cukup cek sampai akar n
        if n % i == 0:
            return False
    return True

angka_awal = int(input("Masukkan angka awal: "))
angka_akhir = int(input("Masukkan angka terakhir: "))

if (angka_awal > angka_akhir):
    print("Maksudnya apa bang? :)")

for i in range(angka_awal, angka_akhir + 1):
    if is_prime(i):
        print("Angka " + str(i) + " bilangan PRIMA")
    else:
        print("Angka " + str(i) + " BUKAN bilangan prima")

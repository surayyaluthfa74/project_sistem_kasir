from Modules.kasir import hitung_total

print("===== SISTEM KASIR =====")

nama_barang = input("Masukkan nama barang : ")
harga = int(input("Masukkan harga barang : "))
jumlah = int(input("Masukkan jumlah barang : "))

total = hitung_total(harga, jumlah)

print("\n===== STRUK BELANJA =====")
print("Nama Barang :", nama_barang)
print("Harga       :", harga)
print("Jumlah      :", jumlah)
print("Total Bayar :", total)
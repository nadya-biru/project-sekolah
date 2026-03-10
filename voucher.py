# Program Voucher Diskon Salon

nama = input("Masukkan nama pelanggan: ")
harga = int(input("Masukkan harga layanan salon: "))
voucher = input("Masukkan kode voucher (A/B/C): ").upper()

if voucher == "A":
    diskon = harga * 0.20
elif voucher == "B":
    diskon = harga * 0.10
elif voucher == "C":
    diskon = harga * 0.05
else:
    diskon = 0

total_bayar = harga - diskon

print("\n--- STRUK SALON ---")
print("Nama Pelanggan :", nama)
print("Harga Layanan  : Rp", harga)
print("Kode Voucher   :", voucher)
print("Diskon         : Rp", int(diskon))
print("Total Bayar    : Rp", int(total_bayar))
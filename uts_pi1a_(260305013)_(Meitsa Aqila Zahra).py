print ("=== TOKO INDONESIA KENYANG | Kasir: Meitsa Aqila Zahra (260305013) ===")
pembeli = input("Nama Pembeli: Max ") 

h1, q1 = float(input("Nasi Kebuli (Rp) : ")), int(input("Jumlah Nasi Kebuli    : "))
h2, q2 = float(input("Mie Ayam (Rp) : ")), int(input("Jumlah Mie Ayam    : "))
member = input("Member? (ya/tidak): ").strip().lower()  == "ya" 
bayar = float(input("Uang Tunai (Rp)   : "))

subtotal = (h1 * q1) + (h2 * q2)
ppn = subtotal * 0.11
total = round(subtotal + ppn)
dapat_voucher = (total >= 100000) and member
kembali = int(bayar - total )

uang_l50000= kembali // 50000; s = kembali % 50000
uang_l20000 = s // 20000;       s = s % 20000
uang_l10000 = s // 10000;       s = s % 10000
uang_l5000 = s // 5000;         s = s % 5000
uang_l2000 = s // 2000;        s = s % 2000
uang_l1000 = s //   1000;        s = s % 1000  

print(f"\nSubtotal: Rp{subtotal:,.0f} | PPN 11%: Rp{ppn:,.0f} | Total: Rp{total:,.0f}")
print(f"Pembeli : {pembeli} | Dapat Voucher: {dapat_voucher}")
print(f"Kembali : Rp{kembali:,.0f} -> 50rb:{uang_l50000}, 20rb:{uang_l20000}, 10rb:{uang_l10000}, 5rb:{uang_l5000}, 2rb:{uang_l2000}, 1rb:{uang_l1000}, sisa:Rp{s}")
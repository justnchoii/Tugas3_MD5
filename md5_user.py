import hashlib


print("=== DATA USER AWAL ===")
nama = input("Masukkan nama: ")
email = input("Masukkan email: ")
hp = input("Masukkan nomor HP: ")


data_awal = nama + email + hp


hash_awal = hashlib.md5(data_awal.encode()).hexdigest()

print("\nHash MD5 Awal :", hash_awal)


print("\n=== DATA USER BARU ===")
nama_baru = input("Masukkan nama baru: ")
email_baru = input("Masukkan email baru: ")
hp_baru = input("Masukkan nomor HP baru: ")


data_baru = nama_baru + email_baru + hp_baru


hash_baru = hashlib.md5(data_baru.encode()).hexdigest()

print("\nHash MD5 Baru :", hash_baru)


if hash_awal == hash_baru:
    print("Data tidak berubah")
else:
    print("Data telah berubah")
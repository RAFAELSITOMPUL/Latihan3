# Program untuk memasukkan beberapa nama dan menampilkan salam perpisahan
print("=" * 50)
print("PROGRAM INPUT NAMA BERULANG")
print("=" * 50)

# Inisialisasi variabel untuk menampung nama-nama
daftar_nama = []

# Loop untuk meminta input nama sebanyak yang diinginkan
print("\nMasukkan nama-nama (ketik 'python' untuk mengakhiri)")
print("-" * 50)

while True:
    nama = input("\nMasukkan nama : ")
    print(f"Nama saya {nama}")
    
    # Simpan nama ke dalam list
    daftar_nama.append(nama)
    
    # Jika nama yang dimasukkan adalah 'python', hentikan loop
    if nama.lower() == "python":
        break

# Menampilkan pesan perpisahan
print("\ngoodbye python")

# Menampilkan semua nama yang telah dimasukkan
print("\n" + "=" * 50)
print("DAFTAR NAMA YANG DIMASUKKAN:")
print("=" * 50)
for i, nama in enumerate(daftar_nama, 1):
    print(f"{i}. {nama}")

print("\n" + "=" * 50)
print("PROGRAM SELESAI")
print("=" * 50)
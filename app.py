class KategoriNode:
    def __init__(self, nama_kategori):
        self.nama = nama_kategori
        self.sub_kategori = []

    def tambah_sub(self, node_kategori):
        self.sub_kategori.append(node_kategori)

    def tampilkan_tree(self, level=0):
        indentasi = "    " * level
        simbol = "↳ " if level > 0 else "📦 "
        print(f"{indentasi}{simbol}{self.nama}")
        
        for sub in self.sub_kategori:
            sub.tampilkan_tree(level + 1)

    def cari_node(self, target_nama):
        # Mencari node spesifik untuk menambahkan anak di bawahnya
        if self.nama.lower() == target_nama.lower():
            return self
            
        for sub in self.sub_kategori:
            hasil = sub.cari_node(target_nama)
            if hasil:
                return hasil
                
        return None

    def cari_jalur(self, target, path=""):
        # Mencari jalur lengkap (breadcrumb) seperti studi kasus sebelumnya
        jalur_saat_ini = path + " > " + self.nama if path else self.nama
        
        if self.nama.lower() == target.lower():
            return jalur_saat_ini
            
        for sub in self.sub_kategori:
            hasil = sub.cari_jalur(target, jalur_saat_ini)
            if hasil:
                return hasil
                
        return None

# ==========================================
# PROGRAM UTAMA (INTERAKTIF)
# ==========================================

def jalankan_program():
    print("=== Selamat Datang di Pembuat Struktur Kategori ===")
    nama_root = input("Masukkan nama kategori utama (Root) [misal: Toko Saya]: ")
    if not nama_root:
        nama_root = "Toko Saya"
        
    root = KategoriNode(nama_root)

    while True:
        print("\n" + "="*40)
        print("MENU PILIHAN:")
        print("1. Lihat Struktur Kategori (Tree)")
        print("2. Tambah Sub-Kategori Baru")
        print("3. Cari Jalur Kategori")
        print("4. Keluar")
        print("="*40)
        
        pilihan = input("Pilih menu (1/2/3/4): ")

        if pilihan == '1':
            print("\n--- STRUKTUR SAAT INI ---")
            root.tampilkan_tree()

        elif pilihan == '2':
            induk_nama = input("\nMasukkan nama kategori induk tempat Anda ingin menambahkan cabang: ")
            induk_node = root.cari_node(induk_nama)
            
            if induk_node:
                anak_nama = input(f"Masukkan nama sub-kategori baru di bawah '{induk_node.nama}': ")
                induk_node.tambah_sub(KategoriNode(anak_nama))
                print(f"✅ Berhasil menambahkan '{anak_nama}' di bawah '{induk_node.nama}'.")
            else:
                print(f"❌ Kategori '{induk_nama}' tidak ditemukan! Pastikan ejaannya benar.")

        elif pilihan == '3':
            target_cari = input("\nMasukkan nama kategori yang ingin dicari jalurnya: ")
            hasil = root.cari_jalur(target_cari)
            
            if hasil:
                print(f"✅ Ditemukan! Jalur: {hasil}")
            else:
                print(f"❌ Kategori '{target_cari}' tidak ditemukan dalam sistem.")

        elif pilihan == '4':
            print("\nTerima kasih telah mencoba simulasi Tree! Sampai jumpa.")
            break

        else:
            print("\n❌ Pilihan tidak valid, silakan masukkan angka 1, 2, 3, atau 4.")

# Menjalankan program jika file ini dieksekusi
if __name__ == "__main__":
    jalankan_program()
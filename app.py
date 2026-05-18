import sqlite3
import sys

def init_db():
    conn = sqlite3.connect('buku.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS buku (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            judul TEXT NOT NULL,
            penulis TEXT NOT NULL,
            tahun INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def tambah_buku():
    print("\n--- Tambah Buku Baru ---")
    judul = input("Judul: ")
    penulis = input("Penulis: ")
    try:
        tahun = int(input("Tahun Terbit: "))
    except ValueError:
        print("Error: Tahun harus berupa angka.")
        return

    conn = sqlite3.connect('buku.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO buku (judul, penulis, tahun) VALUES (?, ?, ?)', (judul, penulis, tahun))
    conn.commit()
    conn.close()
    print("Buku berhasil ditambahkan!")

def tampilkan_buku():
    print("\n--- Daftar Buku ---")
    conn = sqlite3.connect('buku.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM buku')
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("Tidak ada data buku.")
    else:
        print(f"{'ID':<5} {'Judul':<30} {'Penulis':<20} {'Tahun':<6}")
        print("-" * 65)
        for row in rows:
            print(f"{row[0]:<5} {row[1]:<30} {row[2]:<20} {row[3]:<6}")

def update_buku():
    tampilkan_buku()
    try:
        book_id = int(input("\nMasukkan ID buku yang ingin diupdate: "))
    except ValueError:
        print("Error: ID harus berupa angka.")
        return

    conn = sqlite3.connect('buku.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM buku WHERE id = ?', (book_id,))
    book = cursor.fetchone()

    if not book:
        print("Buku tidak ditemukan.")
        conn.close()
        return

    print(f"Data saat ini - Judul: {book[1]}, Penulis: {book[2]}, Tahun: {book[3]}")
    judul = input("Judul baru (kosongkan jika tidak ingin berubah): ") or book[1]
    penulis = input("Penulis baru (kosongkan jika tidak ingin berubah): ") or book[2]
    tahun_input = input("Tahun baru (kosongkan jika tidak ingin berubah): ")
    tahun = int(tahun_input) if tahun_input else book[3]

    cursor.execute('''
        UPDATE buku SET judul = ?, penulis = ?, tahun = ? WHERE id = ?
    ''', (judul, penulis, tahun, book_id))
    conn.commit()
    conn.close()
    print("Buku berhasil diperbarui!")

def hapus_buku():
    tampilkan_buku()
    try:
        book_id = int(input("\nMasukkan ID buku yang ingin dihapus: "))
    except ValueError:
        print("Error: ID harus berupa angka.")
        return

    conn = sqlite3.connect('buku.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM buku WHERE id = ?', (book_id,))
    
    if cursor.rowcount > 0:
        print("Buku berhasil dihapus!")
    else:
        print("Buku tidak ditemukan.")
    
    conn.commit()
    conn.close()

def main_menu():
    init_db()
    while True:
        print("\n=== SISTEM MANAJEMEN BUKU ===")
        print("1. Tampilkan Semua Buku")
        print("2. Tambah Buku")
        print("3. Update Buku")
        print("4. Hapus Buku")
        print("5. Keluar")
        
        pilihan = input("Pilih menu (1-5): ")
        
        if pilihan == '1':
            tampilkan_buku()
        elif pilihan == '2':
            tambah_buku()
        elif pilihan == '3':
            update_buku()
        elif pilihan == '4':
            hapus_buku()
        elif pilihan == '5':
            print("Terima kasih!")
            sys.exit()
        else:
            print("Pilihan tidak valid.")

if __name__ == '__main__':
    main_menu()

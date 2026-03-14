import redis

def main():
    try:
        # Menghubungkan ke Redis server lokal
        r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
        
        # Test koneksi
        if r.ping():
            print("Berhasil terhubung ke Redis Server!")

        # Operasi SET dan GET
        print("\n--- Menyimpan Data ---")
        r.set('tugas', 'Topik Khusus - Instalasi Redis')
        print("Data 'tugas' berhasil disimpan.")

        print("\n--- Mengambil Data ---")
        value = r.get('tugas')
        print(f"Nilai dari key 'tugas': {value}")

        # Operasi List (Push & Range)
        print("\n--- Mengelola List ---")
        # Hapus list jika sudah ada sebelumnya
        r.delete('teknologi')
        
        r.rpush('teknologi', 'Python')
        r.rpush('teknologi', 'Redis')
        r.rpush('teknologi', 'GitHub')
        
        items = r.lrange('teknologi', 0, -1)
        print(f"Isi dari list 'teknologi': {items}")
        
    except redis.exceptions.ConnectionError as e:
        print(f"Gagal terhubung ke Redis: {e}")

if __name__ == '__main__':
    main()

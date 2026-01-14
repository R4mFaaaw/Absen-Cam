import sqlite3
from werkzeug.security import generate_password_hash

# 1. Koneksi ke database
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# 2. Buat tabel users
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

# 3. Buat password hash
password_admin = generate_password_hash("admin123")
password_guru = generate_password_hash("guru123")

# 4. Masukkan data user
cursor.execute(
    "INSERT OR IGNORE INTO users (username, password, role) VALUES (?,?,?)",
    ("admin", password_admin, "admin")
)

cursor.execute(
    "INSERT OR IGNORE INTO users (username, password, role) VALUES (?,?,?)",
    ("guru1", password_guru, "guru")
)

# 5. Simpan & tutup
conn.commit()
conn.close()

print("Tabel users berhasil dibuat & data admin/guru ditambahkan.")


# LANGKAH 4 — CEK (OPSIONAL TAPI DISARANKAN)
# Buat file kecil untuk cek:
"""
import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("SELECT username, role FROM users")
print(cursor.fetchall())

# output:
# [('admin', 'admin'), ('guru1', 'guru')]


"""
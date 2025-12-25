from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
DB_NAME = "database.db"

# Veritabanı bağlantısı fonksiyonu
# Bu fonksiyon, SQLite veritabanı ile bağlantı kurar.
# Her işlemde tekrar tekrar yazmamak için ayrı bir fonksiyon olarak tanımlanmıştır.
def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Sütünlara isimle erişebilmek için (dict benzeri yapı)
    return conn

# Veritabanı tablosunu oluşturma fonksiyonu
# Uygulama ilk çalıştığında veritabanı tablosunun varlığını kontrol eder, yoksa oluşturur.
def create_table():
    conn = get_db_connection()
    cursor = conn.cursor()
    # 'todos' adında bir tablo oluşturuyoruz.
    # id: Benzersiz kimlik (Primary Key)
    # title: Görev başlığı (Metin)
    # complete: Tamamlanma durumu (Boolean - 0 veya 1)
    # deadline: Bitiş tarihi (Metin - YYYY-MM-DD formatında)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            complete BOOLEAN NOT NULL DEFAULT 0,
            deadline TEXT
        )
    ''')
    
    # Mevcut tabloya 'deadline' kolonunu eklemek için basit bir migrasyon kontrolü
    # Eğer tablo önceden oluşmuşsa ve deadline yoksa hata verebilir, bunu handle ediyoruz.
    try:
        cursor.execute('ALTER TABLE todos ADD COLUMN deadline TEXT')
    except sqlite3.OperationalError:
        # Kolon zaten varsa hata verir, bunu yok sayıyoruz.
        pass
        
    conn.commit()
    conn.close()

# Ana Sayfa Rotası (Google gibi arama motorları ve kullanıcılar ilk buraya gelir)
# Görevleri veritabanından çeker ve index.html şablonuna gönderir.
@app.route('/')
def index():
    create_table() # Her ihtimale karşı tablo kontrolü
    conn = get_db_connection()
    todos = conn.execute('SELECT * FROM todos ORDER BY deadline ASC, id DESC').fetchall() # Tarihe göre sırala
    conn.close()
    return render_template('index.html', todos=todos)

# Görev Ekleme Rotası
# Formdan gelen veriyi alır ve veritabanına kaydeder.
@app.route('/add', methods=['POST'])
def add():
    title = request.form.get('title') # HTML formundaki 'title' inputunu al
    deadline = request.form.get('deadline') # Tarih bilgisini al
    
    if title:
        conn = get_db_connection()
        conn.execute('INSERT INTO todos (title, complete, deadline) VALUES (?, ?, ?)', (title, False, deadline))
        conn.commit()
        conn.close()
    return redirect(url_for('index')) # İşlem bitince ana sayfaya dön

# Görev Düzenleme Rotası (Yeni)
@app.route('/edit/<int:todo_id>', methods=['POST'])
def edit(todo_id):
    title = request.form.get('title')
    deadline = request.form.get('deadline')
    
    conn = get_db_connection()
    conn.execute('UPDATE todos SET title = ?, deadline = ? WHERE id = ?', (title, deadline, todo_id))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

# Görev Durumu Güncelleme Rotası (Tamamlandı/Tamamlanmadı)
# Belirtilen ID'li görevin durumunu tersine çevirir.
@app.route('/update/<int:todo_id>')
def update(todo_id):
    conn = get_db_connection()
    todo = conn.execute('SELECT * FROM todos WHERE id = ?', (todo_id,)).fetchone()
    
    # Yeni değeri mevcut değerin tersi yap (True ise False, False ise True)
    new_complete = not todo['complete']
    
    conn.execute('UPDATE todos SET complete = ? WHERE id = ?', (new_complete, todo_id))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

# Görev Silme Rotası
# Belirtilen ID'li görevi veritabanından kalıcı olarak siler.
@app.route('/delete/<int:todo_id>')
def delete(todo_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM todos WHERE id = ?', (todo_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Debug=True geliştirme aşamasında hataları görmek için faydalıdır.
    # Prodüksiyonda (EC2) kapatılması veya Gunicorn kullanılması önerilir.
    create_table() # Uygulama başlarken tabloyu oluştur
    app.run(debug=True, host='0.0.0.0', port=5000)

# Ürün Gereksinim Belgesi (PRD) - To-Do List Web Uygulaması

**Ders:** ISE 465 Bulut Bilişim  
**Konu:** AWS EC2 Üzerinde Python Flask ile To-Do List Uygulaması

## 1. Proje Özeti
Bu proje, kullanıcıların günlük görevlerini yönetebilmeleri için geliştirilen, Python Flask tabanlı, basit ama işlevsel bir web uygulamasıdır. Veritabanı olarak SQLite kullanılacak olup, kullanıcı arayüzü Bootstrap framework'ü ile modern ve responsive (mobil uyumlu) bir tasarıma sahip olacaktır. Proje, Bulut Bilişim dersi kapsamında AWS EC2 (Ubuntu) sunucusu üzerinde yayına alınarak gerçek bir bulut ortamında çalışma deneyimi sunacaktır.

## 2. Teknoloji Yığını (Tech Stack)
Projenin geliştirilmesinde ve yayına alınmasında aşağıdaki teknolojiler kullanılacaktır:

*   **Backend (Arka Uç):** [Python 3](https://www.python.org/) ve [Flask](https://flask.palletsprojects.com/) (Hafif web framework)
*   **Database (Veritabanı):** [SQLite](https://www.sqlite.org/index.html) (Sunucu gerektirmeyen, dosya tabanlı veritabanı)
*   **Frontend (Ön Uç):** HTML5, CSS3, [Bootstrap 5](https://getbootstrap.com/) (Hızlı UI tasarımı için)
*   **Deployment (Dağıtım):** AWS EC2 (Ubuntu Linux), Nginx (Reverse Proxy), Gunicorn (Production WSGI Server)
*   **Araçlar:** Git, Pip (Paket Yöneticisi)

## 3. Fonksiyonel Gereksinimler
Uygulama aşağıdaki temel fonksiyonları yerine getirmelidir:

1.  **Görev Ekleme:** Kullanıcılar bir metin kutusuna görev yazıp, **bir bitiş tarihi (deadline) seçerek** "Ekle" butonuna tıklayarak yeni görev oluşturabilmelidir.
2.  **Görev Listeleme:** Eklenen görevler, veritabanından çekilerek ana sayfada dinamik bir liste halinde gösterilmelidir.
3.  **Durum Güncelleme (Tamamlandı):** Kullanıcılar tamamladıkları görevleri işaretleyebilmeli (örneğin bir "Tamamla" butonu veya checkbox ile) ve bu görevlerin görsel stili değişmelidir (örn. üstü çizili).
4.  **Görev Silme:** Kullanıcılar listeden kaldırmak istedikleri görevleri "Sil" butonu ile kalıcı olarak silebilmelidir.
5.  **Görev Düzenleme:** Kullanıcılar mevcut görevlerin başlığını veya tarihini düzenleyebilmelidir.

## 4. Bulut Mimarisi ve Dağıtım Planı (AWS EC2)
Uygulama, AWS Free Tier kapsamında bir EC2 instance üzerinde çalıştırılacaktır.

### Adım 1: AWS EC2 Kurulumu
*   **OS:** Ubuntu Server 22.04 LTS (veya 24.04).
*   **Instance Type:** t2.micro.
*   **Güvenlik Grubu:** SSH (Port 22), HTTP (Port 80) ve HTTPS (Port 443) trafiğine izin verilecek.

### Adım 2: Sunucu Ortamının Hazırlanması
*   Sunucu paketlerinin güncellenmesi (`sudo apt update && sudo apt upgrade`).
*   Python ve pip kurulumu (`sudo apt install python3-pip python3-venv`).
*   Nginx sunucusunun kurulumu (`sudo apt install nginx`).

### Adım 3: Uygulamanın Yayına Alınması
1.  Kodların sunucuya çekilmesi (Git ile veya SCP ile).
2.  Python sanal ortamının (venv) oluşturulması ve `requirements.txt` ile bağımlılıkların yüklenmesi.
3.  **Gunicorn** ile uygulamanın servis olarak çalıştırılması (Systemd service dosyası oluşturulacak).
4.  **Nginx** yapılandırması ile gelen HTTP isteklerinin (Port 80) Gunicorn'a (yerel port, örn. 8000) yönlendirilmesi (Reverse Proxy).

## 5. Dosya Yapısı (Project Structure)
Projenin düzenli ve anlaşılır olması için aşağıdaki klasör yapısı izlenecektir:

```text
flask-todo-app/
├── app.py                  # Ana uygulama dosyası (Route'lar ve mantık)
├── models.py               # Veritabanı modelleri (DB tabloları) - (Opsiyonel, app.py içinde de olabilir)
├── requirements.txt        # Proje için gerekli Python kütüphaneleri
├── static/                 # Statik dosyalar (CSS, JS, Resimler)
│   ├── css/
│   │   └── style.css       # Özel CSS kodları
│   └── img/                # (Varsa) Resim dosyaları
├── templates/              # HTML şablonları (Jinja2)
│   ├── base.html           # Ana şablon (Header, Footer, Scriptler)
│   └── index.html          # Görev listesi ve ekleme formu
└── instance/
    └── todo.db             # SQLite veritabanı dosyası (Flask otomatik oluşturur)
```

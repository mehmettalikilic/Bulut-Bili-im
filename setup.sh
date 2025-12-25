#!/bin/bash

# setup.sh - AWS EC2 Ubuntu Kurulum ve Başlatma Scripti
# Kullanım: Bu dosyayı sunucuya atın ve 'bash setup.sh' komutu ile çalıştırın.

echo ">>> Sistem güncellemeleri yapılıyor..."
sudo apt-get update && sudo apt-get upgrade -y

echo ">>> Gerekli paketler (Python3, Pip, Venv, Nginx) kuruluyor..."
sudo apt-get install -y python3-pip python3-venv nginx

echo ">>> Python Sanal Ortam (Virtual Environment) oluşturuluyor..."
# Proje klasöründe olduğumuz varsayılıyor
python3 -m venv venv

echo ">>> Sanal ortam aktif ediliyor ve kütüphaneler yükleniyor..."
source venv/bin/activate
pip install -r requirements.txt

echo ">>> Uygulama Gunicorn servis olarak test ediliyor..."
# Arka planda çalışması için basit bir nohup komutu veya direkt gunicorn testi
# Ödev için basitçe Gunicorn'u başlatıp port 8000'i dışarı açtığımızı varsayalım.
# Prodüksiyonda systemd service dosyası önerilir ama burada hızlı başlangıç yapıyoruz.

# Nginx ayarı (basit proxy pass)
# Default site config'ini silip yerine bizimkini koyuyoruz
sudo rm /etc/nginx/sites-enabled/default
sudo bash -c 'cat > /etc/nginx/sites-available/todo_app <<EOF
server {
    listen 80;
    server_name _;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
    }
}
EOF'

sudo ln -s /etc/nginx/sites-available/todo_app /etc/nginx/sites-enabled/
sudo systemctl restart nginx

echo ">>> Uygulama başlatılıyor (Gunicorn)..."
echo "Uygulamanız arka planda çalışacak."
nohup gunicorn -w 4 -b 127.0.0.1:8000 app:app > app.log 2>&1 &

echo ">>> KURULUM TAMAMLANDI!"
echo "Uygulamaya tarayıcınızdan EC2 Public IP adresi ile erişebilirsiniz."

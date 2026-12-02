# SANTEE Online Store

SANTEE merupakan website toko online untuk pemesanan minuman dan dessert berbasis Django.

## Fitur
- Registrasi, login dan logout pelanggan
- Katalog dan kategori produk
- Pemesanan produk
- Perhitungan total harga otomatis
- Pengurangan stok otomatis
- Riwayat dan tracking pesanan
- Pengelolaan produk melalui administrator
- Pengelolaan status pesanan

## Teknologi
- Python
- Django
- SQLite
- HTML, CSS dan JavaScript

## Cara Menjalankan

1. python -m venv .venv
2. .\.venv\Scripts\Activate.ps1
3. pip install -r requirements.txt
4. python -c "from django.core.management.utils import get_random_secret_key; from pathlib import Path; p=Path('.secret_key'); p.exists() or p.write_text(get_random_secret_key(), encoding='utf-8')"
5. python manage.py migrate
6. python manage.py createsuperuser
7. python manage.py runserver

## Akses Website

- Pelanggan: http://127.0.0.1:8000/
- Administrator: http://127.0.0.1:8000/admin/

Database lokal tidak disertakan untuk melindungi data pengguna. Produk dapat ditambahkan melalui administrator.

## Slogan

Saatnya Santai, Saatnya Santee.

## Memuat Data Produk Demo
Jalankan python manage.py loaddata produk_demo.json setelah migrate pada database baru.

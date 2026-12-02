from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator


class Produk(models.Model):

    KATEGORI_CHOICES = [
        ('tea', 'Tea'),
        ('coffee', 'Coffee'),
        ('milkshake', 'Milkshake'),
        ('ube_cheese', 'Ube Cheese'),
        ('dessert', 'Dessert'),
    ]

    kategori = models.CharField(
        max_length=30,
        choices=KATEGORI_CHOICES,
        default='tea'
    )

    nama = models.CharField(max_length=100)

    harga = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    stok = models.PositiveIntegerField(default=0)
    deskripsi = models.TextField(blank=True)

    foto = models.ImageField(
        upload_to='produk/',
        blank=True
    )

    tersedia = models.BooleanField(default=True)
    tanggal_dibuat = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nama

    class Meta:
        verbose_name = 'Produk'
        verbose_name_plural = 'Produk'


class Pesanan(models.Model):

    STATUS_CHOICES = [
        ('menunggu', 'Menunggu'),
        ('diterima', 'Diterima'),
        ('diproses', 'Diproses'),
        ('selesai', 'Selesai'),
        ('dibatalkan', 'Dibatalkan'),
    ]

    pelanggan = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT
    )

    produk = models.ForeignKey(
        Produk,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    nama_produk = models.CharField(max_length=100)

    jumlah = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)]
    )

    harga_satuan = models.PositiveIntegerField()
    total_harga = models.PositiveIntegerField()

    nama_penerima = models.CharField(max_length=100)
    nomor_hp = models.CharField(max_length=20)
    alamat = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='menunggu'
    )

    tanggal_pesanan = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Pesanan #{self.id} - {self.nama_produk}"

    class Meta:
        verbose_name = 'Pesanan'
        verbose_name_plural = 'Pesanan'
        ordering = ['-tanggal_pesanan']
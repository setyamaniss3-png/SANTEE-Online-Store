from django.contrib import admin, messages
from django.urls import path, reverse
from django.shortcuts import redirect, get_object_or_404
from django.utils.html import format_html
from django.middleware.csrf import get_token
from django.core.exceptions import PermissionDenied
from django.views.decorators.http import require_POST

from .models import Produk, Pesanan


@admin.register(Produk)
class ProdukAdmin(admin.ModelAdmin):

    list_display = (
        'nama',
        'harga',
        'stok',
        'tersedia',
    )

    search_fields = ('nama',)
    list_filter = ('tersedia',)
    list_editable = ('harga', 'stok', 'tersedia')
    ordering = ('nama',)


@admin.register(Pesanan)
class PesananAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'pelanggan',
        'nama_produk',
        'jumlah',
        'format_total',
        'status',
        'tombol_aksi',
    )

    search_fields = (
        'nama_penerima',
        'nama_produk',
        'pelanggan__username',
    )

    list_filter = ('status', 'tanggal_pesanan')

    readonly_fields = (
        'pelanggan',
        'produk',
        'nama_produk',
        'jumlah',
        'harga_satuan',
        'total_harga',
        'nama_penerima',
        'nomor_hp',
        'alamat',
        'status',
        'tanggal_pesanan',
    )

    ordering = ('-tanggal_pesanan',)

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    @admin.display(description='Total Harga')
    def format_total(self, obj):
        return 'Rp' + format(
            obj.total_harga, ','
        ).replace(',', '.')

    def get_urls(self):

        urls = super().get_urls()

        custom_urls = [
            path(
                '<int:pesanan_id>/aksi/<str:aksi>/',
                self.admin_site.admin_view(
                    require_POST(self.ubah_status)
                ),
                name='santee_ubah_status'
            ),
        ]

        return custom_urls + urls

    def get_list_display(self, request):

        def tombol(request_obj):
            return self.buat_tombol(request, request_obj)

        tombol.short_description = 'Aksi Pesanan'

        return (
            'id',
            'pelanggan',
            'nama_produk',
            'jumlah',
            'format_total',
            'status',
            tombol,
        )

    def tombol_aksi(self, obj):
        return '-'

    def buat_tombol(self, request, obj):

        if not self.has_change_permission(request, obj):
            return '-'

        pilihan = {
            'menunggu': ('terima', 'Terima', '#198754'),
            'diterima': ('proses', 'Proses', '#2563eb'),
            'diproses': ('selesai', 'Selesai', '#343b0b'),
        }

        if obj.status not in pilihan:
            return format_html(
                '<strong>{}</strong>',
                obj.get_status_display()
            )

        aksi, label, warna = pilihan[obj.status]

        url = reverse(
            'admin:santee_ubah_status',
            args=[obj.id, aksi]
        )

        return format_html(
            '<button type="submit" '
            'formaction="{}" formmethod="post" '
            'name="csrfmiddlewaretoken" value="{}" '
            'style="background:{};color:white;'
            'padding:9px 16px;border:none;'
            'border-radius:8px;cursor:pointer;">'
            '{}</button>',
            url,
            get_token(request),
            warna,
            label
        )

    def ubah_status(self, request, pesanan_id, aksi):

        pesanan = get_object_or_404(
            Pesanan,
            id=pesanan_id
        )

        if not self.has_change_permission(request, pesanan):
            raise PermissionDenied

        perubahan = {
            'terima': ('menunggu', 'diterima'),
            'proses': ('diterima', 'diproses'),
            'selesai': ('diproses', 'selesai'),
        }

        if aksi not in perubahan:
            messages.error(request, 'Aksi tidak valid.')

        else:
            status_awal, status_baru = perubahan[aksi]

            berhasil = Pesanan.objects.filter(
                id=pesanan_id,
                status=status_awal
            ).update(status=status_baru)

            if berhasil:
                messages.success(
                    request,
                    'Status pesanan berhasil diperbarui.'
                )

            else:
                messages.error(
                    request,
                    'Urutan status pesanan tidak sesuai.'
                )

        return redirect(
            'admin:toko_pesanan_changelist'
        )


admin.site.site_header = "Administrator SANTEE"
admin.site.site_title = "SANTEE Admin"
admin.site.index_title = "Dashboard Toko SANTEE"
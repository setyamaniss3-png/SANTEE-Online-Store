from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db import transaction
from django.db.models import F

from .models import Produk, Pesanan
from .forms import PesananForm


# Halaman katalog
def katalog(request):
    produk = Produk.objects.filter(
        tersedia=True,
        stok__gt=0
    ).order_by('nama')

    return render(request, 'toko/katalog.html', {
        'produk': produk
    })


# Registrasi pelanggan
def daftar(request):
    if request.user.is_authenticated:
        return redirect('katalog')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(
                request,
                'Pendaftaran akun berhasil!'
            )

            return redirect('katalog')

    else:
        form = UserCreationForm()

    return render(request, 'toko/daftar.html', {
        'form': form
    })


# Login pelanggan
def masuk(request):
    if request.user.is_authenticated:
        return redirect('katalog')

    if request.method == 'POST':
        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(
                request,
                'Selamat datang di SANTEE!'
            )

            return redirect('katalog')

    else:
        form = AuthenticationForm(request)

    return render(request, 'toko/login.html', {
        'form': form
    })


# Logout pelanggan
@require_POST
def keluar(request):
    logout(request)
    return redirect('katalog')


# Pemesanan minuman
@login_required(login_url='masuk')
def pesan(request, produk_id):

    produk = get_object_or_404(
        Produk,
        id=produk_id,
        tersedia=True
    )

    if request.method == 'POST':

        form = PesananForm(request.POST)

        if form.is_valid():

            jumlah = form.cleaned_data['jumlah']

            with transaction.atomic():

                berhasil = Produk.objects.filter(
                    id=produk.id,
                    tersedia=True,
                    stok__gte=jumlah
                ).update(
                    stok=F('stok') - jumlah
                )

                if berhasil:

                    produk.refresh_from_db()

                    pesanan = form.save(commit=False)

                    pesanan.pelanggan = request.user
                    pesanan.produk = produk
                    pesanan.nama_produk = produk.nama
                    pesanan.harga_satuan = produk.harga
                    pesanan.total_harga = produk.harga * jumlah
                    pesanan.status = 'menunggu'

                    pesanan.save()

                    messages.success(
                        request,
                        'Pesanan berhasil dibuat!'
                    )

                    return redirect('riwayat')

                else:
                    form.add_error(
                        'jumlah',
                        'Stok minuman tidak mencukupi.'
                    )

    else:
        form = PesananForm(initial={'jumlah': 1})

    produk.refresh_from_db()

    return render(request, 'toko/pesan.html', {
        'produk': produk,
        'form': form
    })


# Riwayat pesanan pelanggan
@login_required(login_url='masuk')
def riwayat(request):

    pesanan = Pesanan.objects.filter(
        pelanggan=request.user
    ).order_by('-tanggal_pesanan')

    return render(request, 'toko/riwayat.html', {
        'pesanan': pesanan
    })
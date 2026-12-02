from django import forms
from .models import Pesanan


class PesananForm(forms.ModelForm):

    class Meta:
        model = Pesanan

        fields = [
            'nama_penerima',
            'nomor_hp',
            'alamat',
            'jumlah',
        ]

        labels = {
            'nama_penerima': 'Nama Penerima',
            'nomor_hp': 'Nomor HP',
            'alamat': 'Alamat Pengiriman',
            'jumlah': 'Jumlah Pembelian',
        }

        widgets = {
            'nama_penerima': forms.TextInput(
                attrs={
                    'placeholder': 'Masukkan nama lengkap'
                }
            ),

            'nomor_hp': forms.TextInput(
                attrs={
                    'placeholder': 'Contoh: 081234567890',
                    'type': 'tel'
                }
            ),

            'alamat': forms.Textarea(
                attrs={
                    'placeholder': 'Masukkan alamat lengkap',
                    'rows': 3
                }
            ),

            'jumlah': forms.NumberInput(
                attrs={
                    'min': 1
                }
            ),
        }
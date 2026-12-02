from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from toko import views


urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.katalog, name='katalog'),

    path('login/', views.masuk, name='masuk'),

    path('daftar/', views.daftar, name='daftar'),

    path('logout/', views.keluar, name='keluar'),

    path(
        'pesan/<int:produk_id>/',
        views.pesan,
        name='pesan'
    ),

    path(
        'riwayat/',
        views.riwayat,
        name='riwayat'
    ),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
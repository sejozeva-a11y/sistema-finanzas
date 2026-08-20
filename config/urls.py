from django.contrib import admin
from django.urls import path
from finanzas import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard_view, name='dashboard'),
    path('movimiento/crear-rapido/', views.crear_movimiento_rapido, name='crear_movimiento_rapido'),
]
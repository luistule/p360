from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("tradiciones/", views.tradiciones, name="tradiciones"),
    path("textiles/", views.textiles, name="textiles"),
    path("gastronomia/", views.gastronomia, name="gastronomia"),
    path("artesanias/", views.artesanias, name="artesanias"),
    path("ubicacion/", views.ubicacion, name="ubicacion"),
    path("turismo/", views.turismo, name="turismo"),
    path("turismo/nuevo/", views.lugar_crear, name="lugar_crear"),
    path("turismo/<int:pk>/editar/", views.lugar_editar, name="lugar_editar"),
    path("turismo/<int:pk>/eliminar/", views.lugar_eliminar, name="lugar_eliminar"),
    path("artesanos/", views.artesanos, name="artesanos"),
    path("artesanos/<int:pk>/eliminar/", views.artesano_eliminar, name="artesano_eliminar"),
    path("contacto/", views.contacto, name="contacto"),
]

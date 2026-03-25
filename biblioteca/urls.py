from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('libri/', views.lista_libri, name='lista'),
    path('libri/<int:id>/', views.dettaglio_libro, name='dettaglio'),
    path('catalogo/', views.catalogo, name='catalogo'),
    path('aggiungi/', views.aggiungilibro, name='aggiungi'),
    path('modifica/<int:id>/', views.modificalibro, name='modifica'),
    path('elimina/<int:id>/', views.eliminalibro, name='elimina'),
]

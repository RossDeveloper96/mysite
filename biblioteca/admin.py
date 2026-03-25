from django.contrib import admin
from .models import Libro
# Register your models here.

#admin.site.register(Libro)

@admin.register (Libro)
class LibroAdmin ( admin . ModelAdmin ) :
    list_display = ['titolo', 'autore', 'anno','genere']
    list_filter = ['autore', 'anno']
    search_fields = ['titolo', 'autore']
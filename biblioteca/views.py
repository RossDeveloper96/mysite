from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.urls import reverse
from .models import Libro
from django . contrib . auth . decorators import login_required


# Create your views here.
libri = [
{'titolo': '1984', 'autore': 'Orwell'} ,
{'titolo': 'Dune', 'autore': 'Herbert'} ,
{'titolo': 'Il Nome della Rosa', 'autore': 'Eco'} ,
]

def home(request) :
    return HttpResponse("Benvenuti nella Biblioteca Django !")

def lista_libri (request) :
# Passa la lista al template ( come return di funzione )
    libri = Libro.objects.all() # SELECT * FROM biblioteca_libro
    return render (request,'biblioteca/lista.html',{'libri': libri })

def dettaglio_libro (request, id) :
# id dalla URL , come parametro funzione
    libro = libri[int(id)]
    return HttpResponse (f"<h1>{ libro ['titolo']} </h1>" f"<p> Autore : {libro ['autore']} </p>")

def catalogo (request) :# Nuovo : totalelibri + filtri nel template
    return render (request , 'biblioteca/catalogo.html', {'libri': libri ,'totalelibri': len(libri) # Conta dinamica
})


# CREATE
@login_required
def aggiungilibro(request):
    if request.method == 'POST':
        Libro.objects.create(
            titolo=request.POST['titolo'],
            autore=request.POST['autore'],
            anno=int(request.POST['anno'])
        )
        return redirect('lista')
    return render(request, 'biblioteca/aggiungi.html')

# UPDATE
@login_required
def modificalibro(request, id):
    libro = Libro.objects.get(id=id)
    if request.method == 'POST':
        libro.titolo = request.POST['titolo']
        libro.autore = request.POST['autore']
        libro.anno = int(request.POST['anno'])
        libro.save()
        return redirect('lista')
    return render(request, 'biblioteca/modifica.html', {'libro': libro})

# DELETE
@login_required
def eliminalibro(request, id):
    Libro.objects.get(id=id).delete()
    return redirect('lista')

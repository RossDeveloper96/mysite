from django.db import models

# Create your models here.

class Libro(models.Model) :
    titolo = models.CharField(max_length =200)
    autore = models.CharField(max_length =100)
    anno = models.IntegerField()
    genere = models . CharField ( max_length =100 , null = True ,blank = True )

def __str__ ( self ) :
    return f"{self.titolo} di {self.autore}"
from django.db import models


class Dato(models.Model):
    nombre = models.CharField(max_length=100)
    valor = models.IntegerField()

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.IntegerField()
    stock = models.IntegerField()

    def __str__(self):
        return self.nombre    


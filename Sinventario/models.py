from django.db import models # type: ignore

class Producto(models.Model):
    id = models.AutoField(primary_key=True)
    descripcion = models.CharField(max_length=50, verbose_name='Descripción')
    marca = models.CharField(max_length=50, verbose_name='Marca')
    procedencia = models.CharField(max_length=50, verbose_name='Procedencia')
    cantidad = models.IntegerField(verbose_name='Cantidad')
    precio = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Precio')
    stockmax = models.IntegerField(verbose_name='Stock Máximo')
    stockmin = models.IntegerField(verbose_name='Stock Mínimo')
    imagen = models.ImageField(upload_to='imagenes', null=True, blank=True)    
    
    def _str_(self):
        return self.descripcion+"-"+self.marca+"-"+self.procedencia
class Cliente(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50, verbose_name='Nombre')
    apellido = models.CharField(max_length=50, verbose_name='Apellido')
    dni = models.CharField(max_length=8, verbose_name='DNI')
    telefono = models.CharField(max_length=15, verbose_name='Teléfono')
    email = models.EmailField(max_length=100, verbose_name='Email')
    
    def _str_(self):
        return self.nombre+" "+self.apellido

# Create your models here.
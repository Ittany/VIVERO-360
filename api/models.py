from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal
class Product(models.Model):
    CATEGORIES = [(x,x) for x in ['Plantas','Semillas','Macetas','Sustratos','Herramientas']]
    nombre = models.CharField(max_length=120)
    precio = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    stock = models.PositiveIntegerField(default=0)
    categoria = models.CharField(max_length=30, choices=CATEGORIES)
    class Meta:
        ordering = ['nombre','id']
    def __str__(self): return self.nombre

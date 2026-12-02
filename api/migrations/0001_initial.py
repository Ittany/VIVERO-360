from django.db import migrations, models
from django.core.validators import MinValueValidator
from decimal import Decimal
class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name='Product', fields=[('id',models.BigAutoField(primary_key=True,serialize=False,auto_created=True,verbose_name='ID')),('nombre',models.CharField(max_length=120)),('precio',models.DecimalField(max_digits=10,decimal_places=2,validators=[MinValueValidator(Decimal('0.01'))])),('stock',models.PositiveIntegerField(default=0)),('categoria',models.CharField(max_length=30,choices=[(x,x) for x in ['Plantas','Semillas','Macetas','Sustratos','Herramientas']]))],options={'ordering':['nombre','id']})]

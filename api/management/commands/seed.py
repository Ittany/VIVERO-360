from django.core.management.base import BaseCommand
from api.models import Product
class Command(BaseCommand):
    def handle(self,*args,**kwargs):
        for n,c,p,s in [('Lavanda','Plantas',18,24),('Helecho espada','Plantas',25,12),('Suculenta echeveria','Plantas',9,32),('Semillas de albahaca','Semillas',5,40),('Maceta de terracota','Macetas',22,4),('Humus de lombriz 2 kg','Sustratos',16,18),('Pala de mano','Herramientas',19,0),('Sustrato universal 5 L','Sustratos',14,7)]:
            Product.objects.get_or_create(nombre=n,defaults={'categoria':c,'precio':p,'stock':s})

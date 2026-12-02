from rest_framework import viewsets, filters
from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie
from .models import Product
from .serializers import ProductSerializer
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre','categoria']
    ordering_fields = ['nombre','precio','stock']
@ensure_csrf_cookie
def dashboard(request):
    return render(request,'dashboard.html')

from django.contrib import admin
from django.urls import path, include
from api.views import dashboard
from api.health import health
urlpatterns = [path('',dashboard),path('admin/',admin.site.urls),path('api/',include('api.urls')),path('health/',health)]

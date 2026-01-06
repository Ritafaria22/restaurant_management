from django.contrib import admin
from django.urls import path, include
 
urlpatterns = [
   
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('orders/', include('orders.urls')),
    path('inventory/', include('inventory.urls')),
    path('reports/', include('reports.urls')),
     
    path('menu/', include('menu.urls')),
]

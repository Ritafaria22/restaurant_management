from django.contrib import admin
from .models import Item, Purchase, Stock, KitchenStock

@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ('item', 'quantity', 'price', 'date')
 
 

@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = ('item', 'quantity', 'unit', 'purchase')

@admin.register(KitchenStock)
class KitchenStockAdmin(admin.ModelAdmin):
    list_display = ('stock', 'quantity')

admin.site.register(Item)

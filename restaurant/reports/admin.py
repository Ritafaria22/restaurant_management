from django.contrib import admin
from .models import SalesReport 
# Register your models here.

@admin.register(SalesReport)
class SalesReportAdmin(admin.ModelAdmin):
    list_display = ('date', 'total_sales', 'total_orders', 'generated_by')
    readonly_fields = ('date', 'total_sales', 'total_orders', 'generated_by')
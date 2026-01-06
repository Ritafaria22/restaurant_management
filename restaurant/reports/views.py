from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.db.models import Sum
from orders.models import Order  
from .models import SalesReport

from datetime import date


@login_required
def generate_daily_report(request):
    if not (request.user.is_superuser or request.user.account_type in ['admin', 'manager']):
        return redirect('dashboard_redirect')   

    today = date.today()

     
    orders = Order.objects.filter(created_at__date=today, cancel=False)   

     
    total_orders = orders.count()
    total_sales = 0
    
    for order in orders:
        for item in order.items.all():   
            total_sales += item.quantity * item.menu_item.price  # use related menu_item price

    context = {
        'date': today,
        'total_orders': total_orders,
        'total_sales': total_sales,
        'orders': orders,
    }

    return render(request, 'reports/daily_report.html', context)
from django.urls import path
from . import views

 

urlpatterns = [
    path('', views.order_list, name='order_list'),
    # path('orders/add/', views.add_order, name='add_order'),
    path('orders/receipt/<int:id>/', views.order_receipt, name='order_receipt'),

    path('delete/<int:id>/', views.order_delete, name='order_delete'),
    # path('edit/<int:id>/', views.order_edit, name='order_delete'),
    path('orders/add/', views.order_add_edit, name='order_add'),
    path('orders/edit/<int:id>/', views.order_add_edit, name='order_edit'),

]

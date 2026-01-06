from django.urls import path
from . import views
 

urlpatterns = [
    # -------------------
    # ITEM URLs
    # -------------------
    path('items/', views.item_list, name='item_list'),
    path('items/add/', views.add_item, name='add_item'),
    path('items/edit/<int:id>/', views.edit_item, name='edit_item'),
    path('items/delete/<int:id>/', views.delete_item, name='delete_item'),

    # -------------------
    # PURCHASE URLs
    # -------------------
    path('purchases/', views.purchase_list, name='purchase_list'),
    path('purchases/add/', views.add_purchase, name='add_purchase'),
    path('purchases/edit/<int:id>/', views.edit_purchase, name='edit_purchase'),
    path('purchases/delete/<int:id>/', views.delete_purchase, name='delete_purchase'),
    # -------------------
    # STOCK URLs
    # -------------------
    path('stocks/', views.stock_list, name='stock_list'),
    path('stocks/add/', views.add_stock, name='add_stock'),
    path('stocks/edit/<int:id>/', views.edit_stock, name='edit_stock'),
    path('stocks/delete/<int:id>/', views.delete_stock, name='delete_stock'),

    # -------------------
    # KITCHEN STOCK URLs
    # -------------------
    path('kitchen-stocks/', views.kitchen_stock_list, name='kitchen_stock_list'),
    path('kitchen-stocks/add/', views.add_kitchen_stock, name='add_kitchen_stock'),
    path('kitchen-stocks/edit/<int:id>/', views.edit_kitchen_stock, name='edit_kitchen_stock'), 
    path('kitchen-stocks/delete/<int:id>/', views.delete_kitchen_stock, name='delete_kitchen_stock'),



  
    # path('', views.ItemList.as_view(),name='item_list'),
    # path('add/', views.menu_add, name='menu_add'),  
    # path('edit/<int:id>/', views.menu_edit, name='menu_edit'),
        # Add new menu item for class based views
    # path('add/', views.ItemAddOrEdit.as_view(), name='item_add'),
    # path('edit/<int:id>/', views.ItemAddOrEdit.as_view(), name='item_edit'),
    # path('delete/<int:id>/', views.item_delete, name='item_delete'), 
    # path('kitchen_stock/', views.KitchenStockList.as_view(), name='kitchen_stock_list'),
    # path('kitchen_stock/add/', views.KitchenStockAddOrEdit.as_view(), name='kitchen_stock_add'),
    # path('kitchen_stock/edit/<int:id>/', views.KitchenStockAddOrEdit.as_view(), name='kitchen_stock_edit'),
    # path('kitchen_stock/delete/<int:id>/', views.kitchen_stock_delete, name='kitchen_stock_delete'),
    # #for purchases
    # path('purchases/', views.PurchaseList.as_view(), name='purchase_list'),
    # path('purchases/add/', views.PurchaseAddOrEdit.as_view(), name='purchase_add'),
    # path('purchases/edit/<int:id>/', views.PurchaseAddOrEdit.as_view(), name='purchase_edit'),
    # path('purchases/delete/<int:id>/', views.purchase_delete, name='purchase_delete'),
]

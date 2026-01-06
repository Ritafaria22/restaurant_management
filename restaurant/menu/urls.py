from django.urls import path
from . import views
 

urlpatterns = [
    path('', views.Menulist.as_view(),name='menu_list'),
    # path('add/', views.menu_add, name='menu_add'),  
    # path('edit/<int:id>/', views.menu_edit, name='menu_edit'),
        # Add new menu item
    path('add/', views.MenuAddOrEdit.as_view(), name='menu_add'),
    

    # Edit existing menu item
    path('edit/<int:id>/', views.MenuAddOrEdit.as_view(), name='menu_edit'),
    path('delete/<int:id>/', views.menu_delete, name='menu_delete'), 
]

 

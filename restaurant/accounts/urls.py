from django.urls import path,include
from . import views

urlpatterns = [
   path('login/', views.user_login, name='login'),
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    
    
    path('staff/manage/', views.manage_staff, name='manage_staff'),
    path('staff/add/', views.add_user, name='add_user'),
    path('staff/edit/<int:account_no>/', views.edit_user, name='edit_user'),
    path('staff/delete/<int:account_no>/', views.delete_user, name='delete_user'),
    path('dashboard/', views.dashboard_redirect, name='dashboard_redirect'),
    
 
   
    ### manage_inventory ###
    path('logout/', views.user_logout, name='logout'),
]  
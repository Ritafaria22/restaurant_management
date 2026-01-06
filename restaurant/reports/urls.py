from django.urls import path
from . import views

urlpatterns = [
    path('daily/', views.generate_daily_report, name='daily_report'),
]

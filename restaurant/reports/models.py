from django.db import models

 
from accounts.models import MainUser

class SalesReport(models.Model):
    date = models.DateField(auto_now_add=True)
    total_sales = models.DecimalField(max_digits=12, decimal_places=2)
    total_orders = models.PositiveIntegerField()
    generated_by = models.ForeignKey(MainUser,on_delete=models.SET_NULL,null=True,limit_choices_to={'role__in': ['admin', 'manager']}
    )

    def __str__(self):
        return f"Sales Report - {self.date}"


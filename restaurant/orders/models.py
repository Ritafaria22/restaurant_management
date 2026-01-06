from django.db import models
from accounts.models import MainUser 
from menu.models import MenuItem
import uuid 

from django.db import models
from django.utils.crypto import get_random_string
from django.db import models
from accounts.models import MainUser
from menu.models import MenuItem
from accounts.constants import ORDER_STATUS

# Order model
class Order(models.Model):
    staff = models.ForeignKey(MainUser,on_delete=models.CASCADE,limit_choices_to={'account_type': 'staff'})
    order_status = models.CharField(max_length=10,choices=ORDER_STATUS,default='Pending')
    cancel = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_amount(self):
        return sum(item.total_price for item in self.items.all())
    
    

    def __str__(self):
        return f"Order #{self.id} - Staff: {self.staff}"

# Each menu item in an order
class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    @property
    def total_price(self):
        return self.menu_item.price * self.quantity
    
    

    def __str__(self):
        return f"{self.menu_item.name} x {self.quantity}"

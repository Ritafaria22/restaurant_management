from django.db import models 
from accounts.models import MainUser
from accounts.constants import UNIT_CHOICES


class Item(models.Model):
    name = models.CharField(max_length=30)
    description = models.TextField(blank=True)
    unit = models.CharField(max_length=10, choices=UNIT_CHOICES, null=True, blank=True)
    

    def __str__(self):
        return self.name


class Purchase(models.Model):
    purchase_id = models.AutoField(primary_key=True)
    item = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True, blank=True, related_name="purchases")
    item_name = models.CharField(max_length=50)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.item and not self.item_name:
            self.item_name = self.item.name
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.item_name} - {self.quantity}"




class Stock(models.Model):
    item = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True, blank=True)
    item_name = models.CharField(max_length=30)
    quantity = models.PositiveIntegerField(default=0)
    unit = models.CharField(max_length=20)
    purchase = models.ForeignKey(Purchase, on_delete=models.SET_NULL, null=True, blank=True)

    def save(self, *args, **kwargs):
        if self.item and not self.item_name:
            self.item_name = self.item.name
        super().save(*args, **kwargs)

    def add_quantity(self, qty, purchase=None):
      
        if purchase and purchase.quantity < qty:
            raise ValueError(f"Not enough quantity in purchase. Available: {purchase.quantity}")

        self.quantity += qty 
        if purchase:
            self.purchase = purchase
        super().save()

        # Deduct from purchase
        if purchase:
            purchase.quantity -= qty
            purchase.save(update_fields=['quantity'])

    def __str__(self):
        return f"{self.item_name} ({self.quantity} {self.unit})"


class KitchenStock(models.Model):
    kitchen_stock_id=models.AutoField(primary_key=True)
    stock = models.ForeignKey(Stock, on_delete=models.SET_NULL, null=True, blank=True)
    item_name = models.CharField(max_length=30)  # 🔥 snapshot
    quantity = models.PositiveIntegerField()

    def save(self, *args, **kwargs):
        if self.stock and not self.item_name:
            self.item_name = self.stock.item_name

        if not self.pk and self.stock:
            if self.stock.quantity < self.quantity:
                raise ValueError("Not enough stock")

            self.stock.quantity -= self.quantity
            self.stock.save(update_fields=["quantity"])

        super().save(*args, **kwargs) 

    def __str__(self):
        return f"{self.item_name} - Kitchen ({self.quantity})"


# class Stock(models.Model):
#     item = models.OneToOneField(Item, on_delete=models.SET_NULL, null=True, blank=True)
#     quantity = models.PositiveIntegerField(default=0)
#     unit = models.CharField(max_length=20)
#     purchase = models.ForeignKey(Purchase, on_delete=models.SET_NULL, null=True, blank=True)
    
#     def save(self, *args, **kwargs):
#         if not self.pk and self.purchase:
#             if self.purchase.quantity < self.quantity:
#                 raise ValueError(
#                     f"Not enough quantity in Purchase. Available: {self.purchase.quantity}"
#                 )
#             self.purchase.quantity -= self.quantity
#             self.purchase.save(update_fields=["quantity"])

#         super().save(*args, **kwargs)

#     def __str__(self):
#         return f"{self.item.name} ({self.quantity} {self.unit})"

    
# class KitchenStock(models.Model):
#     kitchen_stock_id = models.AutoField(primary_key=True)
#     # Allow stock to be null if deleted
#     stock = models.ForeignKey(Stock, on_delete=models.SET_NULL, null=True, blank=True)
#     quantity = models.PositiveIntegerField()

#     def save(self, *args, **kwargs):
#         if not self.pk and self.stock:
#             if self.stock.quantity < self.quantity:
#                 raise ValueError(
#                     f"Not enough stock. Available: {self.stock.quantity}"
#                 )
#             self.stock.quantity -= self.quantity
#             self.stock.save(update_fields=["quantity"])

#         super().save(*args, **kwargs)

#     def __str__(self):
#         if self.stock and self.stock.item:
#             return f"{self.stock.item.name} - Kitchen ({self.quantity})"
#         return f"Unknown Stock - Kitchen ({self.quantity})"
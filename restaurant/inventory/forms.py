from django import forms 
from .models import Stock, Item, Purchase, KitchenStock 

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ['name', 'description']
    
        widgets = {
             
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            
        }


class StockForm(forms.ModelForm):
    class Meta:
        model = Stock
        fields = ['item', 'quantity', 'unit', 'purchase']
    
        widgets = {
             'item': forms.Select(attrs={'class': 'form-control'}),
             'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
             'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
             'unit': forms.TextInput(attrs={'class': 'form-control'}),
        
        }
            
           
    


    #for backend user restrictions #tokhn forms a user=request.user dite hobe
    # def __init__(self, *args, **kwargs):
    #     logged_in_user = kwargs.pop('user', None)  # get request.user
    #     super().__init__(*args, **kwargs)

    #     # Staff cannot edit
    #     if logged_in_user and logged_in_user.account_type == 'staff':
    #         for field in self.fields.values():
    #             field.disabled = True

from django import forms
from django.db.models import Sum
 

class KitchenStockForm(forms.ModelForm):
    class Meta:
        model = KitchenStock
        fields = ['stock', 'quantity']
        widgets = {
            'stock': forms.Select(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }
 

class PurchaseForm(forms.ModelForm):
    class Meta:
        model = Purchase
        fields = ['item', 'quantity', 'price']
        widgets = {
            'item': forms.Select(attrs={'class': 'form-control'}),
             
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
        }
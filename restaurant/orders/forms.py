from django import forms
from .models import Order, OrderItem 



class OrderForm(forms.ModelForm):
    class Meta:
        model = Order 
        exclude = ('staff',) 

    

# Form for each menu item in the order
class OrderItemForm(forms.ModelForm):
    class Meta:
        model = OrderItem
        fields = ['menu_item', 'quantity']

# Formset to handle multiple items in one order
OrderItemFormSet = forms.inlineformset_factory(
    Order,
    OrderItem,
    form=OrderItemForm,
    extra=2,       # number of blank forms to show
    can_delete=True  # allow removing items from the order
)

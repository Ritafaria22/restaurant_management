from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Order
from .forms import OrderForm, OrderItemFormSet, OrderItem
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Order
from .forms import OrderForm, OrderItemFormSet

@login_required
def order_add_edit(request, id=None):
    # If id exists → edit, else → add
    order = get_object_or_404(Order, pk=id) if id else None

    if request.method == "POST":
        form = OrderForm(request.POST, instance=order)
        formset = OrderItemFormSet(request.POST, instance=order)

        if form.is_valid() and formset.is_valid():
            order_obj = form.save(commit=False)

            # Assign staff only when creating new order
            if not order:
                order_obj.staff = request.user

            order_obj.save()
            formset.instance = order_obj
            formset.save()

            return redirect('order_list')
    else:
        form = OrderForm(instance=order)
        formset = OrderItemFormSet(instance=order)

    return render(request, 'orders/add_order.html', {
        'form': form,
        'formset': formset,
        'is_edit': bool(order),
    })



@login_required
def order_receipt(request, id):
    order = get_object_or_404(Order, pk=id)
    return render(request, 'orders/order_receipt.html', {'order': order})



# class OrderAddOrEdit(LoginRequiredMixin, View):
#     template_name = 'orders/add_order.html'

#     def get(self, request, id=None):
#         # If id exists, it's an edit; otherwise, it's a new order
#         order = get_object_or_404(Order, pk=id) if id else None
        
#         form = OrderForm(instance=order)
#         formset = OrderItemFormSet(instance=order)
        
#         return render(request, self.template_name, {
#             'form': form,
#             'formset': formset,
#             'is_edit': bool(order)
#         })

#     def post(self, request, id=None):
#         order = get_object_or_404(Order, pk=id) if id else None
        
#         form = OrderForm(request.POST, instance=order)
#         formset = OrderItemFormSet(request.POST, instance=order)

#         if form.is_valid() and formset.is_valid():
#             order_obj = form.save(commit=False)
#             # Only assign staff if it's a brand new order
#             if not order:
#                 order_obj.staff = request.user
            
#             order_obj.save()
            
#             # Save the formset (items linked to this order)
#             formset.instance = order_obj
#             formset.save()
#             return redirect('order_list')

#         return render(request, self.template_name, {
#             'form': form,
#             'formset': formset,
#             'is_edit': bool(order)
#         })
   

@login_required
def order_list(request):
    orders = Order.objects.all()
    return render(request, 'orders/order_list.html', {'orders': orders})


# # Edit existing order
# @login_required
# def order_edit(request, id):
#     order = Order.objects.get(pk=id)
#     # Main order form
#     form = OrderForm(request.POST or None, instance=order)

#     # Inline formset for items
#     formset = OrderItemFormSet(request.POST or None, instance=order)

#     if request.method == 'POST':
#         form = OrderForm(request.POST, instance=order)
#         if form.is_valid() and formset.is_valid():
#             form.save()
#             return redirect('order_list')
    
#     context = {
#         'form': form,
#         'formset': formset,
#         'title': 'Edit Order'
#     }
#     return render(request, 'orders/add_order.html', {'form': form, 'title': 'Edit Order'})

# Delete order
@login_required 
def order_delete(request, id):
    order = Order.objects.get(pk=id)
    order.delete()
    return redirect('order_list')
 
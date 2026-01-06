from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from . import models, forms
from accounts.views import dashboard_redirect

# -------------------
# ITEM VIEWS
# -------------------
@login_required
def item_list(request):
    items = models.Item.objects.all()
    return render(request, 'inventory/item_list.html', {'items': items})

@login_required
def add_item(request):
    if request.user.account_type == 'staff':
        return redirect('dashboard_redirect')

    if request.method == 'POST':
        form = forms.ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('item_list')
    else:
        form = forms.ItemForm()

    return render(request, 'inventory/add_item.html', {'form': form})

@login_required
def edit_item(request, id):
    if request.user.account_type == 'staff':
        return redirect('dashboard_redirect')

    item = get_object_or_404(models.Item, pk=id)
    if request.method == 'POST':
        form = forms.ItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('item_list')
    else:
        form = forms.ItemForm(instance=item)

    return render(request, 'inventory/add_item.html', {'form': form})

@login_required
def delete_item(request, id):
    if request.user.account_type == 'staff':
        return redirect('dashboard_redirect')

    get_object_or_404(models.Item, pk=id).delete()
    return redirect('item_list')


# -------------------
# PURCHASE VIEWS
# -------------------
@login_required
def purchase_list(request):
    """Display all purchases"""
    purchases = models.Purchase.objects.all()
    return render(request, 'inventory/purchase_list.html', {'purchases': purchases})

@login_required
def add_purchase(request):
    """Add a new purchase"""
    if request.user.account_type == 'staff':
        return redirect('dashboard_redirect')

    if request.user.account_type == 'manager':
        return redirect('purchase_list')

    if request.method == 'POST':
        form = forms.PurchaseForm(request.POST)
        if form.is_valid():
            purchase = form.save(commit=False)
            purchase.created_by = request.user
            purchase.save()   # Item.quantity increases in model save()
            return redirect('purchase_list')
    else:
        form = forms.PurchaseForm()

    return render(request, 'inventory/add_purchase.html', {'form': form})

@login_required
def edit_purchase(request, id):
    """Edit an existing purchase using the same add template"""
    if request.user.account_type == 'staff':
        return redirect('dashboard_redirect')

    purchase = get_object_or_404(models.Purchase, pk=id)

    if request.method == 'POST':
        form = forms.PurchaseForm(request.POST, instance=purchase)
        if form.is_valid():
            form.save()   # Item.quantity logic handled in model
            return redirect('purchase_list')
    else:
        form = forms.PurchaseForm(instance=purchase)

    return render(request, 'inventory/add_purchase.html', {'form': form})


@login_required
def delete_purchase(request, id):
    if not (
        request.user.is_superuser or
        request.user.account_type in ['admin', 'manager']
    ):
        return redirect('dashboard_redirect')

    get_object_or_404(models.Purchase, pk=id).delete()
    return redirect('purchase_list')



# -------------------
# STOCK VIEWS
# -------------------

@login_required
def stock_list(request):
    stocks = models.Stock.objects.all()
    return render(request, 'inventory/stock_list.html', {'stocks': stocks})

 
@login_required
def add_stock(request):
    if request.method == 'POST':
        form = forms.StockForm(request.POST)
        if form.is_valid():
            item = form.cleaned_data['item']
            quantity = form.cleaned_data['quantity']
            unit = form.cleaned_data['unit']
            purchase = form.cleaned_data.get('purchase')

            # -------------------------
            # Check purchase quantity first
            # -------------------------
            if purchase and purchase.quantity < quantity:
                form.add_error(
                    'quantity',
                    f'Not enough quantity in purchase. Available: {purchase.quantity}'
                )
                return render(request, 'inventory/add_stock.html', {'form': form})

            # -------------------------
            # Check if stock already exists
            # -------------------------
            stock = models.Stock.objects.filter(item=item).first()

            try:
                if stock:
                    # Increase existing stock
                    stock.quantity += quantity
                    if purchase:
                        stock.purchase = purchase
                    stock.save()

                    # 🔹 Deduct from purchase
                    if purchase:
                        purchase.quantity -= quantity
                        purchase.save(update_fields=['quantity'])

                else:
                    # Create new stock
                    stock = models.Stock(
                        item=item,
                        item_name=item.name,
                        quantity=quantity,
                        unit=unit,
                        purchase=purchase
                    )
                    stock.save()

                    # 🔹 Deduct from purchase if provided
                    if purchase:
                        purchase.quantity -= quantity
                        purchase.save(update_fields=['quantity'])

                return redirect('stock_list')

            except ValueError as e:
                form.add_error(None, str(e))
                return render(request, 'inventory/add_stock.html', {'form': form})

    else:
        form = forms.StockForm()

    return render(request, 'inventory/add_stock.html', {'form': form})



    
# @login_required
# def add_stock(request):
#     if request.method == 'POST':
#         form = forms.StockForm(request.POST)
#         if form.is_valid():
#             item = form.cleaned_data['item']
#             quantity = form.cleaned_data['quantity']
#             unit = form.cleaned_data['unit']
#             purchase = form.cleaned_data.get('purchase')

#             # Check if a stock entry already exists for this item
#             stock = models.Stock.objects.filter(item=item).first()
#             if stock:
#                 stock.quantity += quantity  # 🔹 just increase quantity
#                 stock.save()
#             else:
#                 models.Stock.objects.create(
#                     item=item,
#                     item_name=item.name,
#                     quantity=quantity,
#                     unit=unit,
#                     purchase=purchase
#                 )

#             return redirect('stock_list')
#     else:
#         form = forms.StockForm()

#     return render(request, 'inventory/add_stock.html', {'form': form})

@login_required
def edit_stock(request, id):
    stock = get_object_or_404(models.Stock, pk=id)

    if request.method == 'POST':
        old_quantity = stock.quantity  # 🔥 store old value
        old_purchase = stock.purchase

        form = forms.StockForm(request.POST, instance=stock)
        if form.is_valid():
            updated_stock = form.save(commit=False)
            new_quantity = updated_stock.quantity
            purchase = updated_stock.purchase

            if purchase:  # Only if purchase exists
                delta = new_quantity - old_quantity

                if delta > 0:  # Quantity increased
                    if purchase.quantity < delta:
                        form.add_error(
                            'quantity',
                            f'Not enough quantity in purchase. Available: {purchase.quantity}'
                        )
                        return render(
                            request,
                            'inventory/add_stock.html',
                            {'form': form}
                        )
                    purchase.quantity -= delta

                elif delta < 0:  # Quantity decreased
                    purchase.quantity += abs(delta)

                purchase.save(update_fields=['quantity'])

            updated_stock.save()
            return redirect('stock_list')

    else:
        form = forms.StockForm(instance=stock)

    return render(request, 'inventory/add_stock.html', {'form': form})



@login_required
def delete_stock(request, id):
    if not (
        request.user.is_superuser or
        request.user.account_type in ['admin', 'manager']
    ):
        return redirect('dashboard_redirect')

    get_object_or_404(models.Stock, pk=id).delete()
    return redirect('stock_list')


# -------------------
# KITCHEN STOCK VIEWS
# -------------------

@login_required 
def kitchen_stock_list(request):
    # Fetch all kitchen stocks
    stocks = models.KitchenStock.objects.select_related('stock__item').all()
    
    # For each stock, we will check if the original Item exists
    for ks in stocks:
        if ks.stock and ks.stock.item:
            ks.display_name = ks.stock.item.name
        else:
            ks.display_name = ks.item_name + " (Deleted)"

    return render(request, 'inventory/kitchen_stock_list.html', {'stocks': stocks})



@login_required
def add_kitchen_stock(request):
    
    if request.method == 'POST':
        form = forms.KitchenStockForm(request.POST)
        if form.is_valid():
            try:
                form.save()  # Logic in models decreases Item.quantity
                return redirect('kitchen_stock_list')
            except ValueError as e:
                return render(request, 'inventory/add_kitchen_stock.html', {'form': form, 'error': str(e)})
    else:
        form = forms.KitchenStockForm()

    return render(request, 'inventory/add_kitchen_stock.html', {'form': form})


@login_required
def edit_kitchen_stock(request, id):
    kitchen_stock = get_object_or_404(models.KitchenStock, pk=id)
    stock = kitchen_stock.stock  # linked main stock

    if request.method == 'POST':
        old_quantity = kitchen_stock.quantity  # 🔥 old kitchen stock value

        form = forms.KitchenStockForm(request.POST, instance=kitchen_stock)
        if form.is_valid():
            updated_kitchen_stock = form.save(commit=False)
            new_quantity = updated_kitchen_stock.quantity

            if stock:  # Only if main stock exists
                delta = new_quantity - old_quantity  # change in kitchen stock

                if delta > 0:  # increasing kitchen stock
                    if stock.quantity < delta:
                        form.add_error(
                            'quantity',
                            f'Not enough quantity in main stock. Available: {stock.quantity}'
                        )
                        return render(
                            request,
                            'inventory/add_kitchen_stock.html',
                            {'form': form}
                        )
                    stock.quantity -= delta  # deduct only the increase

                elif delta < 0:  # decreasing kitchen stock
                    stock.quantity += abs(delta)  # return to main stock

                stock.save(update_fields=['quantity'])

            updated_kitchen_stock.save()
            return redirect('kitchen_stock_list')

    else:
        form = forms.KitchenStockForm(instance=kitchen_stock)

    return render(request, 'inventory/add_kitchen_stock.html', {'form': form})



@login_required
def delete_kitchen_stock(request, id):
    get_object_or_404(models.KitchenStock, pk=id).delete()
    return redirect('kitchen_stock_list')



















# -------------------
# ITEM VIEWS .(Its logic implementation in models.py and in views.py for showing only using form)
#(customized) 
# -------------------

# class ItemList(View):
#     template_name = 'inventory/item_list.html'

#     def get(self, request):
#         items = models.Item.objects.all()
#         return render(request, self.template_name, {'items': items})


# class ItemAddOrEdit(View):
#     template_name = 'inventory/item_form.html'

#     def get(self, request, id=None):
#         if request.user.account_type == 'staff':
#             return redirect('dashboard_redirect')

#         instance = get_object_or_404(models.Item, pk=id) if id else None
#         form = ItemForm(instance=instance)
#         return render(request, self.template_name, {'form': form, 'is_edit': bool(instance)})

#     def post(self, request, id=None):
#         if request.user.account_type == 'staff':
#             return redirect('dashboard_redirect')

#         instance = get_object_or_404(models.Item, pk=id) if id else None
#         form = ItemForm(request.POST, instance=instance)
#         if form.is_valid():
#             form.save()
#             return redirect('item_list')

#         return render(request, self.template_name, {'form': form, 'is_edit': bool(instance)})


# @login_required
# def item_delete(request, id):
#     if request.user.account_type == 'staff':
#         return redirect('dashboard_redirect')

#     get_object_or_404(models.Item, pk=id).delete()
#     return redirect('item_list')

 

# -------------------
# PURCHASE VIEWS
# -------------------
# class PurchaseList(View):
#     template_name = 'inventory/purchase_list.html'

#     def get(self, request):
#         purchases = models.Purchase.objects.all()
#         return render(request, self.template_name, {'purchases': purchases})


# class PurchaseAddOrEdit(View):
#     template_name = 'inventory/purchase_form.html'

#     def get(self, request, id=None):
#         if request.user.account_type == 'staff':
#             return redirect('dashboard_redirect')

#         if id is None and request.user.account_type == 'manager':
#             return redirect('purchase_list')

#         instance = get_object_or_404(models.Purchase, pk=id) if id else None
#         form = PurchaseForm(instance=instance)
#         return render(request, self.template_name, {'form': form, 'is_edit': bool(instance)})

#     def post(self, request, id=None):
#         if request.user.account_type == 'staff':
#             return redirect('dashboard_redirect')

#         if id is None and request.user.account_type == 'manager':
#             return redirect('purchase_list')

#         instance = get_object_or_404(models.Purchase, pk=id) if id else None
#         form = PurchaseForm(request.POST, instance=instance)

#         if form.is_valid():
#             purchase = form.save(commit=False)
#             purchase.created_by = request.user
#             purchase.save()   # 🔥 stock increase happens in model
#             return redirect('purchase_list')

#         return render(request, self.template_name, {'form': form, 'is_edit': bool(instance)})


# @login_required
# def purchase_delete(request, id):
#     if request.user.account_type != 'admin':
#         return redirect('dashboard_redirect')

#     get_object_or_404(models.Purchase, pk=id).delete()
#     return redirect('purchase_list')




# -------------------
#  STOCK VIEWS 
# -------------------
# class StockList(View):
#     template_name = 'inventory/stock_list.html'

#     def get(self, request):
#         stocks = models.Stock.objects.all()
#         return render(request, self.template_name, {'stocks': stocks})


# class StockAddOrEdit(View):
#     template_name = 'inventory/stock_form.html'

#     def get(self, request, id=None):
#         if request.user.account_type == 'staff':
#             return redirect('dashboard_redirect')

#         if id is None and request.user.account_type == 'manager':
#             return redirect('stock_list')

#         instance = get_object_or_404(models.Stock, pk=id) if id else None
#         form = StockForm(instance=instance)
#         return render(request, self.template_name, {'form': form, 'is_edit': bool(instance)})

#     def post(self, request, id=None):
#         if request.user.account_type == 'staff':
#             return redirect('dashboard_redirect')

#         if id is None and request.user.account_type == 'manager':
#             return redirect('stock_list')

#         instance = get_object_or_404(models.Stock, pk=id) if id else None
#         form = StockForm(request.POST, instance=instance)

#         if form.is_valid():
#             form.save()   # ✅ no quantity logic here
#             return redirect('stock_list')

#         return render(request, self.template_name, {'form': form, 'is_edit': bool(instance)})


# @login_required
# def stock_delete(request, id):
#     if request.user.account_type != 'admin':
#         return redirect('dashboard_redirect')

#     get_object_or_404(models.Stock, pk=id).delete()
#     return redirect('stock_list')



# -------------------
# KITCHEN STOCK VIEWS
# -------------------

# class KitchenStockList(View):
#     template_name = 'inventory/kitchen_stock_list.html'

#     def get(self, request):
#         stocks = models.KitchenStock.objects.all()
#         return render(request, self.template_name, {'stocks': stocks})


# class KitchenStockAddOrEdit(View):
#     template_name = 'inventory/kitchen_stock_form.html'

#     def get(self, request, id=None):
#         instance = get_object_or_404(models.KitchenStock, pk=id) if id else None
#         form = KitchenStockForm(instance=instance)
#         return render(request, self.template_name, {'form': form, 'is_edit': bool(instance)})

#     def post(self, request, id=None):
#         instance = get_object_or_404(models.KitchenStock, pk=id) if id else None
#         form = KitchenStockForm(request.POST, instance=instance)

#         if form.is_valid():
#             try:
#                 form.save()  # 🔥 decrease happens in model
#                 return redirect('kitchen_stock_list')
#             except ValueError as e:
#                 return render(request, self.template_name, {
#                     'form': form,
#                     'is_edit': bool(instance),
#                     'error': str(e)
#                 })

#         return render(request, self.template_name, {'form': form, 'is_edit': bool(instance)})


# @login_required
# def kitchen_stock_delete(request, id):
#     get_object_or_404(models.KitchenStock, pk=id).delete()
#     return redirect('kitchen_stock_list')

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import MenuItem
from .forms import MenuItemForm 
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin

class Menulist(LoginRequiredMixin,View):
    template_name = 'menu/menu_list.html'

    
    def get(self, request):
        items = MenuItem.objects.all()
        return render(request, self.template_name, {'items': items})



class MenuAddOrEdit(View):
    template_name = 'menu/menu_form.html'

    
    def get(self, request, id=None):
        instance = get_object_or_404(MenuItem, pk=id) if id else None
        form = MenuItemForm(instance=instance)
        return render(request, self.template_name, {
            'form': form,
            'is_edit': bool(instance)
        })
    
    
    def post(self, request, id=None):
        instance = get_object_or_404(MenuItem, pk=id) if id else None
        form = MenuItemForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            return redirect('menu_list')
        return render(request, self.template_name, {
            'form': form,
            'is_edit': bool(instance)
        })




# # List menu items
# @login_required
# def menu_list(request):
#     items = MenuItem.objects.all()
#     return render(request, 'menu/menu_list.html', {'items': items})

# # Add menu item
# @login_required
# def menu_add(request):
#     if request.method == 'POST':
#         form = MenuItemForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('menu_list')
#     else:
#         form = MenuItemForm()
#     return render(request, 'menu/menu_form.html', {'form': form, 'title': 'Add Menu Item'})

# # Edit menu item
# @login_required
# def menu_edit(request, id):
#     item = MenuItem.objects.get(pk=id)
#     if request.method == 'POST':
#         form = MenuItemForm(request.POST, instance=item)
#         if form.is_valid():
#             form.save()
#             return redirect('menu_list')
#     else:
#         form = MenuItemForm(instance=item)
#     return render(request, 'menu/menu_form.html', {'form': form, 'title': 'Edit Menu Item'})

from django.shortcuts import get_object_or_404

@login_required
def menu_delete(request, id):
    item = get_object_or_404(MenuItem, pk=id)
    item.delete()
    return redirect('menu_list')
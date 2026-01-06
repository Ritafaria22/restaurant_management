from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import login,logout,authenticate
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
 
from rest_framework.authentication import TokenAuthentication
from django.shortcuts import redirect, render ,get_object_or_404 
from django.contrib.auth.decorators import login_required
from . models import MainUser 
from .forms import UserAdminForm
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
 


def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # Redirect based on account type
            if user.account_type == 'staff':
                return redirect('admin_dashboard')  # staff goes to orders page 
            else:
                return redirect('admin_dashboard')  # other users
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, "accounts/login.html")











############### start of dashboard and user management views #####################

@login_required
def dashboard_redirect(request):
    return redirect("admin_dashboard")      

 
 

#######  FOR DASHBOARDS  ######
@login_required 
def admin_dashboard(request):
    return render(request, 'accounts/admin_dashboard.html')

 


 
 
#     form = UserAdminForm(request.POST or None)

#     if form.is_valid():
#         user = form.save(commit=False)

#         # manager can create ONLY staff
#         if request.user.account_type == "manager":
#             user.account_type = "staff"

#         # admin: no restriction (can create admin/manager/staff)
#         user.save()
#         return redirect("manage_staff")

#     return render(request, "accounts/add_edit_user.html", {"form": form})

# @login_required
# def edit_user(request, user_id):
#     if request.user.account_type == "staff":
#         return redirect("staff_dashboard")

#     user = get_object_or_404(MainUser, id=user_id)

#     # manager cannot edit admin or manager
#     if request.user.account_type == "manager" and user.account_type != "staff":
#         return redirect("manage_staff")

#     form = UserAdminForm(request.POST or None, instance=user)

#     if form.is_valid():
#         form.save()
#         return redirect("manage_staff")

#     return render(request, "accounts/add_edit_user.html", {"form": form})


# @login_required
# def delete_user(request, user_id):
#     if request.user.account_type == "staff":
#         return redirect("staff_dashboard")

#     user = get_object_or_404(MainUser, id=user_id)

#     # manager cannot delete admin or manager
#     if request.user.account_type == "manager" and user.account_type != "staff":
#         return redirect("manage_staff")

#     user.delete()
#     return redirect("manage_staff")


# -------------------------
# Manage Users / Staff
# -------------------------
@login_required
def manage_staff(request):
    if request.user.account_type == "staff":
        return redirect("dashboard_redirect")

    if request.user.is_superuser:
        users = MainUser.objects.all()  # superuser sees all
    elif request.user.account_type == "admin":
        users = MainUser.objects.filter(account_type__in=["manager", "staff"])
    elif request.user.account_type == "manager":
        users = MainUser.objects.filter(account_type="staff")
    else:
        users = MainUser.objects.none()

    return render(request, "accounts/manage_staff.html", {"users": users})

# -------------------------
# Add User
# -------------------------

@login_required
def add_user(request):
    if request.user.account_type == "staff":
        return redirect("dashboard_redirect")

    # Create form instance
    form = UserAdminForm(request.POST or None)

    # Set dropdown choices based on logged-in user
    if request.user.account_type == "manager":
        # Manager can only add staff
        form.fields['account_type'].choices = [('staff', 'Staff')]
        form.fields['account_type'].initial = 'staff'
    elif request.user.account_type == "admin":
        # Admin can add manager or staff
        form.fields['account_type'].choices = [
            ('manager', 'Manager'),
            ('staff', 'Staff')
        ]
        form.fields['account_type'].initial = 'manager'

    if request.method == "POST" and form.is_valid():
        data = form.cleaned_data
        if request.user.account_type == "manager":
            MainUser.objects.create_user(
                username=data["username"],
                password=data["password"],
                account_type="staff",
                email=data.get("email"),
                is_active=True
            )
        elif request.user.account_type == "admin":
            MainUser.objects.create_user(
                username=data["username"],
                password=data["password"],
                account_type=data["account_type"],
                email=data.get("email"),
                is_active=True
            )
        elif request.user.is_superuser:
            MainUser.objects.create_user(
                username=data["username"],
                password=data["password"],
                account_type=data["account_type"],
                email=data.get("email"),
                is_active=True,
                is_superuser=data.get("is_superuser", False)
            )
        return redirect("manage_staff")

    return render(request, "accounts/add_edit_user.html", {"form": form})


# -------------------------
# Edit User
# -------------------------

@login_required
def edit_user(request, account_no):
    if request.user.account_type == 'staff':
        return redirect('dashboard_redirect') 

    user = get_object_or_404(MainUser, account_no=account_no)

    # Manager cannot edit other managers
    if request.user.account_type == 'manager' and user.account_type != 'staff':
        return redirect('dashboard_redirect')

    if request.method == "POST":
        form = UserAdminForm(request.POST or None, instance=user)
        if form.is_valid():
            user = form.save(commit=False)
            if request.user.account_type == 'manager':
                user.account_type = 'staff'  # enforce in the dropdown as staff
            user.save()
            return redirect('manage_staff')
    else:
        form = UserAdminForm(instance=user)

    return render(request, 'accounts/add_edit_user.html', {'form': form})


# Delete User
@login_required
def delete_user(request, account_no):
    if request.user.account_type == 'staff':
        return redirect('dashboard_redirect')

    user = get_object_or_404(MainUser, account_no=account_no)

    # Manager cannot delete managers
    if request.user.account_type == 'manager' and user.account_type != 'staff':
        return redirect('dashboard_redirect')

    if request.method == "POST":
        user.delete()
        return redirect('manage_staff')

    return render(request, 'accounts/confirm_delete.html', {'user': user})











# @login_required
# def delete_user(request, user_id):
#     user = get_object_or_404(MainUser, id=user_id)
#     if request.method == "POST":
#         user.delete()
#         return redirect('manage_staff')
#     return render(request, 'accounts/confirm_delete.html', {'user': user})


 

def user_logout(request):
    logout(request)
    return redirect('login')





# class UserLogoutView(APIView):
#     authentication_classes = [TokenAuthentication]
#     permission_classes = [IsAuthenticated]

#     def post(self, request):
#         # 1️⃣ Delete token if it exists (API logout)
#         if request.auth:
#             request.auth.delete()

#         # 2️⃣ Clear Django session (frontend logout)
#         logout(request)

#         # 3️⃣ Respond differently depending on request type
#         if request.content_type == "application/json":
#             return Response({"detail": "Successfully logged out"}, status=status.HTTP_200_OK)
#         else:
#             # Frontend redirect
#             from django.shortcuts import redirect
#             return redirect("login")  # Adjust the URL name as needed
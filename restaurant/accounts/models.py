from django.db import models

from .constants import ACCOUNT_TYPE, GENDER_TYPE 
from django.contrib.auth.models import AbstractUser 
from rest_framework.authtoken.models import Token 

 
#main user model 
class MainUser(AbstractUser):
    account_type= models.CharField(max_length=20, 
                                  choices=ACCOUNT_TYPE)#role based access
    account_no =  models.AutoField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    gender = models.CharField(max_length=20, choices=GENDER_TYPE) 
    
    EMAIL_FIELD = "email"
    REQUIRED_FIELDS = ["email"]
    def save(self, *args, **kwargs):
        if self.account_type == 'admin':
            self.is_staff = True
            self.is_superuser = True

        elif self.account_type == 'manager':
            self.is_staff = True 
            self.is_superuser = False

        elif self.account_type == 'staff':
            self.is_staff = False
            self.is_superuser = False 
        super().save(*args, **kwargs)
     
    def __str__(self):
        return f"{self.account_no} - {self.account_type} - {self.username}"


# class AdminUserModel(models.Model):
#     user = models.OneToOneField(MainUser, on_delete=models.CASCADE,related_name="admin_account")
#     admin_level = models.CharField(max_length=50)
    
    
#     def __str__(self):
#         return f"{self.user.username} - {self.admin_level}"
      
    
        

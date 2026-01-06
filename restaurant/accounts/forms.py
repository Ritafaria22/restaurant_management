from django import forms
from .models import MainUser
from .constants import ACCOUNT_TYPE, GENDER_TYPE


class UserAdminForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, required=False)
    gender = forms.ChoiceField(choices=GENDER_TYPE)
    account_type = forms.ChoiceField(choices=ACCOUNT_TYPE)

    class Meta:
        model = MainUser 
        fields = ['username', 'email', 'password', 'account_type','gender']

    #getting the logged-in user
    # def __init__(self, *args, **kwargs):
    #     logged_in_user = kwargs.pop('user', None)  #  get request.user
    #     super().__init__(*args, **kwargs)

    #     if logged_in_user and logged_in_user.account_type == 'manager':
    #         self.fields['account_type'].choices = [('staff', 'Staff')]
    #         self.fields['account_type'].initial = 'staff'
    #         self.fields['account_type'].disabled = True



    def save(self, commit=True):
        user = super().save(commit=False)

        user.email = self.cleaned_data.get('email')
        
        if self.cleaned_data['password']:
            user.set_password(self.cleaned_data['password'])
        
        if commit:
            user.save() 
        return user  

    # def save(self, commit=True):
    #     user = super().save(commit=False)
    #     if commit:
    #         user.save()
    #     return user

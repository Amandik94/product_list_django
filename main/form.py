from django.contrib.auth.forms import UserCreationForm
from .models import User
from django import forms
from .models import Product

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.help_text = ''
            field.error_messages = {}
            field.widget.attrs.update({
                'class': 'input'
            })
            self.fields['username'].widget.attrs['placeholder'] = 'Логин'
            self.fields['password1'].widget.attrs['placeholder'] = 'Пароль'
            self.fields['password2'].widget.attrs['placeholder'] = 'Повторите пароль'



class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ('name', 'description', 'price', 'photo')
from django.forms import ModelForm
from .models import Observateur
#from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

User = get_user_model()


class UserForm(UserCreationForm):
    class Meta:
        model = User
        fields = [
            'username',
            'password1',
            'password2'
            ]


class ObservateurForm(ModelForm):
    class Meta:
        model = Observateur
        fields = '__all__'

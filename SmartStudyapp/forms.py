from django import forms
from django.forms import ModelForm
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import User

class RegisterForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['name', 'role', 'password', 'course']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your name'}),
            'role': forms.Select(attrs={'class': 'form-control'}, choices=User.ROLE_CHOICES),  # Dropdown for role
            'password': forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter a secure password'}),
            'course': forms.Select(attrs={'class': 'form-control'}, choices=User.COURSE_CHOICES),  # Dropdown for course
        }

class LoginForm(forms.Form):
    username = forms.CharField(max_length=100, label='Name')
    password = forms.CharField(widget=forms.PasswordInput(), label='Password')
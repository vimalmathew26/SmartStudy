
# SmartStudyapp/views.py

from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from .models import User
from django.contrib import messages
from .forms import RegisterForm, LoginForm
from django import forms
import time



def home(request):
    return render(request, 'home.html')

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            
            try:
                # Check if user exists and password matches
                user = User.objects.get(name=username, password=password)
                # Redirect to dashboard if valid
                return redirect('dashboard')
            except User.DoesNotExist:
                messages.error(request, "Invalid credentials. Please try again.")
                return redirect('login')  # or render the login template with an error message
    else:
        form = LoginForm()

    return render(request, 'registration/login.html', {'form': form})

def register(request):
    form = RegisterForm(request.POST)
    if form.is_valid():
            user=form.save() 
            # messages.success(request, 'User registered successfully!')
            # return redirect('home')  
    return render(request, 'registration/register.html', {'form': form})

def logout_view(request):
    pass

def dashboard(request):
    return render(request, 'dashboard.html')

def tasks(request):
    return render(request, 'tasks.html')

def plans(request):
    return render(request, 'plans.html')

def assignments(request):
    return render(request, 'assignments.html')

def upcomings(request):
    return render(request, 'upcomings.html')

def reminders(request):
    return render(request, 'reminders.html')

def schedules(request):
    return render(request, 'schedules.html')

def progress(request):
    return render(request, 'progress.html')

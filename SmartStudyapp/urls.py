
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),  # Add the dashboard view
    path('plans/', views.plans, name='plans'),
    path('tasks/', views.tasks, name='tasks'),
    path('assignments/', views.assignments, name='assignments'),
    path('upcomings/', views.upcomings, name='upcomings'),
    path('reminders/', views.reminders, name='reminders'),
    path('schedules/', views.schedules, name='schedules'),
    path('progress/', views.progress, name='progress'),
]

from django.db import models

# Create your models here.

class User(models.Model):
    ROLE_CHOICES = [
        ('Teacher', 'Teacher'),
        ('Student', 'Student'),
    ]

    COURSE_CHOICES = [
        ('MCA', 'MCA'),
        ('MBA', 'MBA'),
    ]

    userid = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=50, choices=ROLE_CHOICES)
    password = models.CharField(max_length=128)
    course = models.CharField(max_length=3, choices=COURSE_CHOICES, default='MCA')

    def __str__(self):
        return self.name 


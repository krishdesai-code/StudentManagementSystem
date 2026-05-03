from django.db import models

class Account(models.Model):

    ROLE_CHOICES = [
        ('student','Student'),
        ('professor','Professor'),
    ]

    username = models.CharField(max_length=50,unique=True)
    password = models.CharField(max_length=128)
    role = models.CharField(max_length=10,choices=ROLE_CHOICES)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username
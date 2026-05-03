from django.db import models
from account.models import Account

class Professor(models.Model):

    Dept_choice = [
        ('SCI' , 'science'),
        ('COM' , 'commerce'),
        ('ART' , 'arts'),
    ]

    account = models.OneToOneField(
        Account,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    department = models.CharField(max_length=3,choices=Dept_choice)
    email = models.EmailField(unique=True)
    mobileNo = models.CharField(max_length=10)

    def __str__(self):
        return self.name
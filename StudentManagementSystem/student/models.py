from django.db import models
from account.models import Account

class Student(models.Model):

    account = models.OneToOneField(
        Account,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    genderChoices = [
        ('M','Male'),
        ('F','Female'),
        ('O','Other'),
    ]

    StreamChoices = [
        ('SCI','Science'),
        ('COM','Commerce'),
        ('ART','Arts'),
    ]

    mediumChoices = [
        ('ENG','English'),
        ('GUJ','Gujarati'),
        ('HIN','Hindi'),
    ]

    rollno = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=1,choices=genderChoices)
    dob = models.DateField(null=False)
    std = models.IntegerField()
    email = models.EmailField(unique=True)
    mobile_no = models.CharField(max_length=12)
    stream = models.CharField(max_length=3,choices=StreamChoices)
    medium = models.CharField(max_length=3,choices=mediumChoices)

    def __str__(self):
        return self.name
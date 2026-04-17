from django.db import models

# Create your models here.
class Member(models.Model):
    GENDER_CHOICES = [
        ("M", "Homme"),
        ("F", "Femme"),
    ]

    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    join_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.full_name


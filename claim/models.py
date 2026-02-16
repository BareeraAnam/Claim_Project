
from django.contrib.auth.models import AbstractUser
from django.db import models
class User(AbstractUser):
    ROLE_CHOICES = (
        ('superadmin','Super Admin'),
        ('orgadmin','Org Admin'),
        ('practiceuser','Practice User'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, blank=True, null=True)
    organization = models.ForeignKey('Organization', null=True, blank=True, on_delete=models.SET_NULL)
    practice = models.ForeignKey('Practice', null=True, blank=True, on_delete=models.SET_NULL)

class Organization(models.Model):
    name = models.CharField(max_length=255)

class Practice(models.Model):
    name = models.CharField(max_length=255)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)

class Patient(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    practice = models.ForeignKey(Practice, on_delete=models.CASCADE)

class Claim(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, default='submitted')

class Procedure(models.Model):
    claim = models.ForeignKey(Claim, on_delete=models.CASCADE)
    code = models.CharField(max_length=20)
    cost = models.DecimalField(max_digits=10, decimal_places=2)

class Payment(models.Model):
    claim = models.ForeignKey(Claim, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)




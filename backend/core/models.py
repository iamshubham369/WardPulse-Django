from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('CITIZEN', 'Citizen'),
        ('AUTHORITY', 'Ward Authority'),
        ('CONTRACTOR', 'Contractor'),
        ('ADMIN', 'Admin'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='CITIZEN')
    phone = models.CharField(max_length=15, blank=True, null=True)
    ward = models.ForeignKey('Ward', on_delete=models.SET_NULL, null=True, blank=True, related_name='users')
    
    # Zenith Elite: KYC & Verification
    kyc_number = models.CharField(max_length=50, blank=True, null=True)
    kyc_type = models.CharField(max_length=20, choices=(('AADHAR', 'Aadhar'), ('PHONE', 'Phone'), ('VOTER', 'Voter ID')), blank=True, null=True)
    is_verified = models.BooleanField(default=False)

    # Peak Feature: Gamification
    karma = models.IntegerField(default=0)
    level = models.IntegerField(default=1)
    badges = models.JSONField(default=list, blank=True)

    def __str__(self):
        return f"{self.username} ({self.role})"

class Ward(models.Model):
    name = models.CharField(max_length=100)
    number = models.IntegerField(unique=True)
    boundary_coordinates = models.JSONField(null=True, blank=True) # GeoJSON style
    center_lat = models.FloatField(null=True, blank=True)
    center_lng = models.FloatField(null=True, blank=True)
    
    # Zenith Intelligence Fields
    population = models.IntegerField(default=0)
    sustainability_score = models.FloatField(default=0.0)

    def __str__(self):
        return f"Ward {self.number}: {self.name}"

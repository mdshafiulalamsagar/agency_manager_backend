from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    """
    Custom User model for Agency Management System.
    Extends Django's AbstractUser to include role-based access control.
    """
    
    # Define role choices for the system
    ROLE_CHOICES = (
        ('SUPER_ADMIN', 'Super Admin'),
        ('COMPANY_ADMIN', 'Company Admin'),
        ('MANAGER', 'Manager'),
        ('CLIENT', 'Client'),
    )

    # Additional fields
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='CLIENT')
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.username} - {self.get_role_display()}"
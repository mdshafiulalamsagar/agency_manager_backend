from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    """
    Custom User model for Agency Management System.
    Extends Django's AbstractUser to include role-based access control.
    """
    
    ROLE_CHOICES = (
        ('SUPER_ADMIN', 'Super Admin'),
        ('COMPANY_ADMIN', 'Company Admin'),
        ('MANAGER', 'Manager'),
        ('CLIENT', 'Client'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='CLIENT')
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    
    # New Field added for Multi-tenancy
    company = models.ForeignKey(
        'companies.Company', 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        related_name='users'
    )

    def __str__(self):
        return f"{self.username} - {self.get_role_display()}"
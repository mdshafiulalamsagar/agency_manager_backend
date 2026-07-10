import uuid
from django.db import models

class Company(models.Model):
    """
    Core Tenant Model. Every agency registering on the SaaS will have a Company profile.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    domain_prefix = models.CharField(max_length=100, unique=True, help_text="Unique prefix for the agency (e.g., 'scalerverse')")
    contact_email = models.EmailField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
        
    class Meta:
        verbose_name_plural = "Companies"
from rest_framework import serializers

from .models import Company


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ('id', 'name', 'domain_prefix', 'contact_email', 'is_active', 'created_at')
        read_only_fields = fields
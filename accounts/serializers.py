from django.contrib.auth import get_user_model
from django.db import transaction
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken


from companies.models import Company

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """Read-only user representation for responses."""

    role_display = serializers.CharField(source='get_role_display', read_only=True)
    company = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = (
            'id', 'username', 'email', 'first_name', 'last_name',
            'role', 'role_display', 'phone_number', 'is_verified',
            'company', 'date_joined',
        )
        read_only_fields = fields

    def get_company(self, obj):
        if not obj.company_id:
            return None
        return {
            'id': str(obj.company.id),
            'name': obj.company.name,
            'domain_prefix': obj.company.domain_prefix,
        }


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ('id', 'name', 'domain_prefix', 'contact_email', 'is_active', 'created_at')
        read_only_fields = fields


class RegisterSerializer(serializers.Serializer):
    """
    Register a new Company and its first COMPANY_ADMIN user atomically.
    """

    # User fields
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True)
    first_name = serializers.CharField(max_length=150, required=False, allow_blank=True)
    last_name = serializers.CharField(max_length=150, required=False, allow_blank=True)
    phone_number = serializers.CharField(max_length=15, required=False, allow_blank=True)

    # Company fields
    company_name = serializers.CharField(max_length=255)
    domain_prefix = serializers.CharField(max_length=100)
    company_email = serializers.EmailField(required=False, allow_blank=True)

    def validate_username(self, value):
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError('A user with this username already exists.')
        return value

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError('A user with this email already exists.')
        return value.lower()

    def validate_domain_prefix(self, value):
        cleaned = value.strip().lower()
        if not cleaned.replace('-', '').isalnum():
            raise serializers.ValidationError(
                'domain_prefix can only contain letters, numbers, and hyphens.'
            )
        if Company.objects.filter(domain_prefix__iexact=cleaned).exists():
            raise serializers.ValidationError('This domain prefix is already taken.')
        return cleaned

    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError({'password_confirm': 'Passwords do not match.'})
        return attrs

    @transaction.atomic
    def create(self, validated_data):
        validated_data.pop('password_confirm')

        company = Company.objects.create(
            name=validated_data.pop('company_name'),
            domain_prefix=validated_data.pop('domain_prefix'),
            contact_email=validated_data.pop('company_email', '') or None,
        )

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            phone_number=validated_data.get('phone_number', '') or None,
            role='COMPANY_ADMIN',
            company=company,
        )

        return user


class LoginSerializer(serializers.Serializer):
    """Username/password login. Returns user + JWT tokens."""

    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        from django.contrib.auth import authenticate

        user = authenticate(
            request=self.context.get('request'),
            username=attrs['username'],
            password=attrs['password'],
        )
        if not user:
            raise serializers.ValidationError({'detail': 'Invalid credentials.'})
        if not user.is_active:
            raise serializers.ValidationError({'detail': 'User account is disabled.'})

        attrs['user'] = user
        return attrs


def tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }
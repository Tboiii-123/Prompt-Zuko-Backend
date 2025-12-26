from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser, PermissionsMixin
import secrets, string

def generate_ref_code(prefix='AFF', length=6):
    alphabet = string.ascii_uppercase + string.digits
    return f"{prefix}-{''.join(secrets.choice(alphabet) for _ in range(length))}"


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Users must have an email address')

        user = self.model(email=self.normalize_email(email), **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        
        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)

    # Login info
    user_name = models.CharField(max_length=50, null=True, blank=False)    
    first_name = models.CharField(max_length=50, null=True, blank=True)
    last_name = models.CharField(max_length=50, null=True, blank=True)

    # Affiliate system fields
    referral_code = models.CharField(max_length=32, unique=True, null=True, blank=True)
    referred_by = models.CharField(max_length=32, null=True, blank=True)
    is_affiliate = models.BooleanField(default=False)
    is_partner = models.BooleanField(default=False)
    
    
    created_at = models.DateTimeField(auto_now_add=True)

    # Django Admin flags
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)


    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    def __str__(self):
        return self.email

    def make_affiliate(self):
        if not self.is_affiliate:
            code = generate_ref_code()
            while User.objects.filter(referral_code=code).exists():
                code = generate_ref_code()

            self.referral_code = code
            self.is_affiliate = True
            self.save()

        return self.referral_code

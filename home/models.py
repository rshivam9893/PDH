from django.db import models
from django.contrib.auth.models import AbstractUser,User
from django.utils import timezone
from datetime import date
# from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    ACCOUNT_TYPE = (
        ('Retailer', 'Retailer'),
        ('Wholesaler', 'Wholesaler'),
    )

    organization_name = models.CharField(max_length=200, blank=True)
    organization_address = models.TextField(blank=True)
    license_number = models.CharField(max_length=20, blank=True)
    license_issue_date = models.DateField(default=date.today)
    license_expiry_date = models.DateField(default=date.today)

    owner_name = models.CharField(max_length=200, blank=True)
    owner_aadhaar = models.CharField(max_length=12, blank=True)
    phone = models.CharField(max_length=10, blank=True)
    personal_address = models.TextField(blank=True)

    account_type = models.CharField(max_length=20, choices=ACCOUNT_TYPE, null=True, blank=True)

    def __str__(self):
        return self.username
class Medicines(models.Model):
    TYPES_CHOICES = [
        ('tablets', 'Tablets'),
        ('chewable', 'Chewable'),
        ('effervescent', 'Effervescent'),
        ('coated', 'Coated'),
        ('capsules', 'Capsules'),
        ('odt', 'ODT'),
        ('powders', 'Powders'),
        ('solutions', 'Solutions'),
        ('emulsions', 'Emulsions'),
        ('ointments', 'Ointments'),
        ('creams', 'Creams'),
        ('gels', 'Gels'),
        ('lotions', 'Lotions'),
        ('sprays', 'Sprays'),
        ('inhalers', 'Inhalers'),
        ('nebulizers', 'Nebulizers'),
        ('injections', 'Injections'),
        ('implants', 'Implants'),
        ('ayurvedic', 'Ayurvedic'),
    ]
    med_name = models.CharField(max_length=100)
    med_price = models.FloatField()
    med_is_discontinued = models.BooleanField(default=False)
    med_manufacturer_name = models.CharField(max_length=255)
    med_type = models.CharField(choices=TYPES_CHOICES)
    med_pack_size_label = models.CharField(max_length=255)
    med_short_composition1 = models.CharField(max_length=255)
    med_short_composition2 = models.CharField(max_length=255)

    def __str__(self):
        return self.med_name
    
class PasswordResetOTP(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)

    def is_expired(self):
        return timezone.now() > self.created_at + timezone.timedelta(minutes=5)
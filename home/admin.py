from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
from .models import *

from django.contrib import admin
from .models import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = (
        'organization_name',
        'owner_name',
        'email',
        'phone',
        'account_type',
        'license_number',
        'license_issue_date',
        'license_expiry_date',
    )

    list_filter = ('account_type',)

    search_fields = ('organization_name', 'owner_name', 'email')


class MedicinesAdmin(admin.ModelAdmin):
    list_display = [
        'med_name',
        'med_price',
        'med_manufacturer_name']

admin.site.register(Medicines, MedicinesAdmin)


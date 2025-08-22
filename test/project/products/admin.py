from django.contrib import admin
from .models import Device ,Category,Order

# Register your models here.
admin.site.register(Device)
admin.site.register(Category)
admin.site.register(Order)
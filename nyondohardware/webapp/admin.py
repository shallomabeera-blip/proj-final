from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(Stock)
admin.site.register(Supplier)   
admin.site.register(Member)
admin.site.register(Sale)
admin.site.register(SchemeDeposit)
admin.site.register(SchemePickup)
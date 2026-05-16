from django.contrib import admin
from .models import Product, Store, Price

admin.site.register(Product)
admin.site.register(Store)
admin.site.register(Price)
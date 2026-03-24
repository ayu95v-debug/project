from django.contrib import admin
from .models import Product,Contact,Order,Cart    

admin.site.register(Product)
# admin.site.register(Category)
admin.site.register(Contact)
admin.site.register(Order)
admin.site.register(Cart)


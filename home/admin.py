from django.contrib import admin
from .models import Ledger, Product, Sale
# Register your models here.
class SaleAdmin(admin.ModelAdmin):
    list_display = [
        'ledger',
        'product__name',
        'product__price',
        'quantity',
        'price',
        'date'
    ]
    ordering = [
        'ledger',
        '-date'
    ]
    
admin.site.register(Sale, SaleAdmin)
admin.site.register(Product)
admin.site.register(Ledger)
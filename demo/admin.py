from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('item_name', 'seller_name', 'price', 'category', 'is_approved', 'created_at')
    list_editable = ('is_approved',)
    list_filter = ('is_approved', 'category', 'created_at')
    search_fields = ('item_name', 'description', 'seller_name', 'seller_email')
    actions = ['approve_products']

    @admin.action(description='Approve selected products')
    def approve_products(self, request, queryset):
        queryset.update(is_approved=True)
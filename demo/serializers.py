from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    category_display = serializers.CharField(source='get_category_display', read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'seller_name', 'item_name', 'description', 'price', 'category', 'category_display', 'image', 'created_at']

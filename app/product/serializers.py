from rest_framework import serializers
from app.product.models import Product

class ProductSerializers(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'brand', 'model', 'title', 'description', 'price', 'is_active', 'created_at']


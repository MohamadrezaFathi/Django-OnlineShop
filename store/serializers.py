from rest_framework import serializers
from .models import Product,Category
from rest_framework.exceptions import ValidationError
from django.utils.text import slugify

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields=['id','title','description','top_product']

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id','name','unit_price','inventory','category','description']
        category = CategorySerializer()

    def create(self,validated_data):
        product = Product(**validated_data)
        product.slug = slugify(product.name)
        product.save()
        return product


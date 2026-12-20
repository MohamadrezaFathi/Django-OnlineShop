from rest_framework import serializers
from .models import Product, Category, Comment, Cart
from rest_framework.exceptions import ValidationError
from django.utils.text import slugify
from django.db.models import Count

class CategorySerializer(serializers.ModelSerializer):
    num_of_products = serializers.SerializerMethodField()
    class Meta:
        model = Category
        fields=['id','title','description','num_of_products']

    # def validate(self,data):
    #         if len(data["title"]) < 3:
    #             raise ValidationError('title should be at least 3 characters')
    def get_num_of_products(self,category):
            return category.products.count()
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


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields =['id','name','body']

    def create(self,validated_data):
        product_id = self.context['product_pk']
        return Comment.objects.create(product_id=product_id,**validated_data)

class CartSerializer(serializers.ModelSerializer):
    id = serializers.UUIDField(read_only=True)
    class Meta:
        model = Cart
        fields=['id','created_at']

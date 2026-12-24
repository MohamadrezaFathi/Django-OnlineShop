from rest_framework import serializers
from .models import Product, Category, Comment, Cart, CartItem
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

class AddCartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ['id','product','quantity']

    def create(self, validated_data):
        cart_id=self.context['cart_pk']
        product = validated_data.get('product')
        quantity = validated_data.get('quantity')
        if CartItem.objects.filter(cart_id = cart_id,product_id=product.id).exists():
            cart_item = CartItem.objects.get(cart_id = cart_id,product_id=product.id)
            cart_item.quantity += quantity
            cart_item.save()
        else:
            cart_item = CartItem.objects.create(cart_id=cart_id,**validated_data)

        self.instance = cart_item
        return cart_item

class UpdateCartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ['quantity',]
class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer()
    items_total = serializers.SerializerMethodField()
    class Meta:
        model = CartItem
        fields=['id','product','quantity','items_total']

    def get_items_total(self,cart_item):
        return cart_item.quantity * cart_item.product.unit_price


class CartSerializer(serializers.ModelSerializer):
    id = serializers.UUIDField(read_only=True)
    items = CartItemSerializer(many=True,read_only=True)
    total_price = serializers.SerializerMethodField()
    class Meta:
        model = Cart
        fields=['id','items','total_price']
    def get_total_price(self,cart):
        return sum([item.quantity * item.product.unit_price for item in cart.items.all()])
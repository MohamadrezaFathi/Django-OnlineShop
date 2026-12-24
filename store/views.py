from django.db import transaction, connection
from django.db.models import F, ExpressionWrapper, DecimalField
from django.http import HttpResponse
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.mixins import CreateModelMixin, RetrieveModelMixin,DestroyModelMixin
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Category, Comment, Product, Customer, OrderItem, Order, Cart, CartItem
from .serializers import ProductSerializer, CategorySerializer, CommentSerializer, CartSerializer, CartItemSerializer, \
    AddCartItemSerializer, UpdateCartItemSerializer
from rest_framework import status
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework.viewsets import ModelViewSet, GenericViewSet
from .filters import ProductFilter
from rest_framework.filters import OrderingFilter,SearchFilter
from rest_framework.pagination import PageNumberPagination
from .paginations import DefaultPagination


class ProductViewSet(ModelViewSet):
    serializer_class = ProductSerializer
    queryset = Product.objects.select_related('category').all()
    filter_backends = [DjangoFilterBackend,OrderingFilter,SearchFilter]
    filterset_class = ProductFilter
    ordering_fields = ['name','inventory','unit_price',]
    search_fields = ['name',]
    pagination_class = DefaultPagination

class CategoryViewSet(ModelViewSet):
    serializer_class = CategorySerializer
    queryset = Category.objects.prefetch_related('products').all()

    def delete(self, request, pk):
        category = Category.objects.get(pk=pk)
        if category.products.count() > 0:
            return Response('products is bigger than 0 and you must delete them first')
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class CommentViewSet(ModelViewSet):
    serializer_class = CommentSerializer
    queryset = Comment.objects.all()
    def get_queryset(self):
        product_pk=self.kwargs['product_pk']
        return Comment.objects.filter(product_id=product_pk).all()

    def get_serializer_context(self):
        return {'product_pk': self.kwargs['product_pk']}


class CartItemViewSet(ModelViewSet):
    http_method_names = ['get','post','patch','delete']
    def get_queryset(self):
        cart_pk = self.kwargs['cart_pk']
        return CartItem.objects.select_related('product').filter(cart_id=cart_pk).all()

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return AddCartItemSerializer
        elif self.request.method == 'PATCH':
            return UpdateCartItemSerializer
        return CartItemSerializer
    def get_serializer_context(self):
        return {'cart_pk': self.kwargs['cart_pk']}
class CartViewSet(CreateModelMixin,RetrieveModelMixin,GenericViewSet,DestroyModelMixin):
    serializer_class = CartSerializer
    queryset = Cart.objects.prefetch_related('items').all()




# class ProductList(ListCreateAPIView):
#     serializer_class = ProductSerializer
#     queryset = Product.objects.select_related('category').all()
#
# class ProductDetail(RetrieveUpdateDestroyAPIView):
#     serializer_class = ProductSerializer
#     queryset = Product.objects.select_related('category').all()
#
#
# class CategoryList(ListCreateAPIView):
#     serializer_class = CategorySerializer
#     queryset = Category.objects.prefetch_related('products').all()
#
# class CategoryDetail(RetrieveUpdateDestroyAPIView):
#     serializer_class = CategorySerializer
#     queryset = Category.objects.prefetch_related('products').all()
#
#     def delete(self, request,pk):
#         category = Category.objects.get(pk=pk)
#         if category.products.count() > 0:
#             return Response('products is bigger than 0 and you must delete them first')
#         category.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)





# @api_view(['GET','POST'])
# def product_list(request):
#     if request.method == 'GET':
#         product_query_set = Product.objects.select_related('category').all()
#         serializer = ProductSerializer(product_query_set,many=True,context={'request':request})
#         return Response(serializer.data)
#     elif request.method == 'POST':
#         serializer =ProductSerializer(data = request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data,status=status.HTTP_201_CREATED)


# @api_view(['GET','PUT','DELETE'])
# def product_detail(request,pk):
#     try:
#         product = Product.objects.select_related('category').get(pk=pk)
#     except Product.DoesNotExist:
#         return Response(status = status.HTTP_404_NOT_FOUND)
#     if request.method == 'GET':
#         serializer = ProductSerializer(product)
#         return Response (serializer.data)
#     elif request.method == 'PUT':
#         serializer = ProductSerializer(product,data = request.data)
#         serializer.is_valid()
#         serializer.save()
#         return Response(serializer.data)
#     elif request.method == 'DELETE':
#         product.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)




# @api_view(['GET','POST'])
# def category_list(request):
#     if request.method == 'GET':
#         category_query_set = Category.objects.prefetch_related('products').all()
#         serializer = CategorySerializer(category_query_set,many=True,context={'request':request})
#         return Response(serializer.data)
#     elif request.method == 'POST':
#         serializer =CategorySerializer(data = request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data,status=status.HTTP_201_CREATED)

# @api_view(['GET','PUT','DELETE'])
# def category_detail(request,pk):
#     try:
#         category = Category.objects.get(pk=pk)
#     except Category.DoesNotExist:
#         return Response(status=status.HTTP_404_NOT_FOUND)
#     if request.method=='GET':
#         serializer = CategorySerializer(category)
#         return Response (serializer.data)
#     elif request.method == 'PUT':
#         serializer = CategorySerializer(category,data = request.data)
#         serializer.is_valid()
#         serializer.save()
#         return Response(serializer.data)
#     elif request.method == 'DELETE':
#         if category.products.count() > 0:
#             return Response('products is bigger than 0 and you must delete them first')
#         category.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)


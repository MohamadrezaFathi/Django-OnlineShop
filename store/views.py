from django.db import transaction, connection
from django.db.models import F, ExpressionWrapper, DecimalField
from django.http import HttpResponse
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Category, Comment, Product, Customer, OrderItem, Order
from .serializers import ProductSerializer,CategorySerializer
from rest_framework import status

@api_view(['GET','POST'])
def product_list(request):
    if request.method == 'GET':
        product_query_set = Product.objects.select_related('category').all()
        serializer = ProductSerializer(product_query_set,many=True,context={'request':request})
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer =ProductSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response('Everythind is OK')


@api_view(['GET','PUT','DELETE'])
def product_detail(request,pk):
    try:
        product = Product.objects.select_related('category').get(pk=pk)
    except Product.DoesNotExist:
        return Response(status = status.HTTP_404_NOT_FOUND)
    if request.method == 'GET':
        serializer = ProductSerializer(product)
        return Response (serializer.data)
    elif request.method == 'PUT':
        serializer = ProductSerializer(product,data = request.data)
        serializer.is_valid()
        serializer.save()
        return Response(serializer.data)
    elif request.method == 'DELETE':
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



@api_view()
def category_detail(request,pk):
    try:
        category = Category.objects.get(pk=pk)
    except Category.DoesNotExist:
        return Response(status = status.HTTP_404_NOT_FOUND)
    serializer = CategorySerializer(category)
    return Response (serializer.data)
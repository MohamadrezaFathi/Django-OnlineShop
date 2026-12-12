from django.db import transaction, connection
from django.db.models import F, ExpressionWrapper, DecimalField
from django.http import HttpResponse
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Category, Comment, Product, Customer, OrderItem, Order
from .serializers import ProductSerializer
from rest_framework import status

@api_view()
def product_list(request):
    query_set = Product.objects.select_related('category').all()
    serializer = ProductSerializer(query_set,many=True)
    return Response(serializer.data)

@api_view()
def product_detail(request,id):
    try:
        product = Product.objects.get(pk=id)
    except Product.DoesNotExist:
        return Response(status = status.HTTP_404_NOT_FOUND)
    serializer = ProductSerializer(product)
    return Response (serializer.data)
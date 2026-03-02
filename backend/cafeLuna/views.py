from django.shortcuts import render
from django.http import JsonResponse
from .menu import menu
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Create your views here.

@api_view(['GET'])
def getRoutes(request):
    routes = [
        '/api/menu/',
        '/api/menu/<id>/',
        '/api/drinks/',
        '/api/pastries/',
    ]
    return Response(routes)

@api_view(['GET'])
def getProducts(request):
    return Response(menu)

@api_view(['GET'])
def getProduct(request, pk):
    product = None
    for item in menu:
        if str(item['id']) == str(pk):
            product = item
            break
    return Response(product)
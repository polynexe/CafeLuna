from django.urls import path
from . import views

urlpatterns = [
    path('', views.getRoutes, name='routes'),
    path('menu/', views.getProducts, name='menu'),
    path('menu/<str:pk>/', views.getProduct, name='product'),
]
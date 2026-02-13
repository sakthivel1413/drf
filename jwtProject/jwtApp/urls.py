from django.urls import path
from .views import StoreList, ProductList, StoreDetail#, ProductDetail
from rest_framework.decorators import api_view

urlpatterns = [
    path('storeList/', StoreList),
    path('productList/', ProductList),
    path('storeList/<int:pk>/', StoreDetail),
    # path('productDetail/<int:pk>/', ProductDetail),
]
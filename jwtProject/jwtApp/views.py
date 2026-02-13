from .models import Store, Product
# Create your views here.
from rest_framework import response, status
from rest_framework.decorators import api_view
from .serializers import StoreSerializer, ProductSerializer

@api_view(['GET', 'POST'])
def StoreList(request):
    if request.method == 'GET':
        store = Store.objects.all()
        serializer = StoreSerializer(store, many=True)
        return response.Response(data=serializer.data, status = status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = StoreSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return response.Response(data=serializer.data, status=status.HTTP_201_CREATED)
        return response.Response(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET', 'PUT', 'DELETE'])
def StoreDetail(request, pk):
    if request.method == 'GET':
        try:
            store=Store.objects.get(id=pk)
            serializer=StoreSerializer(store)
            return response.Response(serializer.data, status=status.HTTP_200_OK)
        except Store.DoesNotExist:
            return response.Response(data="Store Not Found",status=status.HTTP_404_NOT_FOUND)
    elif request.method == 'PUT':
        try:
            store=Store.objects.get(id=pk)
            serializer=StoreSerializer(store, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return response.Response(serializer.data, status=status.HTTP_200_OK)
        except Store.DoesNotExist:
            return response.Response(data="Store Not Found", status=status.HTTP_404_NOT_FOUND)
    elif request.method == 'DELETE':
        try:
            store=Store.objects.get(id=pk)
            store.delete()
            return response.Response(data="Store Deleted", status=status.HTTP_204_NO_CONTENT)
        except Store.DoesNotExist:
            return response.Response(data="Store Not Found", status=status.HTTP_404_NOT_FOUND)

@api_view(['GET', 'POST'])
def ProductList(request):
    if request.method == 'GET':
        product = Product.objects.all()
        serializer = ProductSerializer(product, many=True)
        return response.Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return response.Response(serializer.data, status=status.HTTP_201_CREATED)
        return response.Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
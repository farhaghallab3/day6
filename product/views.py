from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .models import Product
from .serializers import ProductSerializer
from django.shortcuts import get_object_or_404

# GET: list all products
class ProductListAPIView(APIView):
    permission_classes = [permissions.AllowAny]
    def get(self, request):
        products = Product.objects.all()
        return Response(ProductSerializer(products, many=True).data)

# POST: create product
class ProductCreateAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]   # require auth to create
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# PUT: update full product (requires id in URL)
class ProductUpdateAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def put(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# PATCH: partial update
class ProductPartialUpdateAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def patch(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# DELETE
class ProductDeleteAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def delete(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

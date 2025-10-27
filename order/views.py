from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .models import Order
from .serializers import OrderSerializer
from product.models import Product
from django.shortcuts import get_object_or_404

# GET: list orders (for admin or authenticated)
class OrderListAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        orders = Order.objects.all()
        return Response(OrderSerializer(orders, many=True).data)

# POST: create order (available to authenticated users or open depending)
class OrderCreateAPIView(APIView):
    permission_classes = [permissions.AllowAny]  # or IsAuthenticated if you want
    def post(self, request):
        serializer = OrderSerializer(data=request.data)
        if serializer.is_valid():
            # set user if authenticated
            order = serializer.save(user=request.user if request.user.is_authenticated else None)
            return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# PUT / PATCH / DELETE for orders (admin/auth)
class OrderUpdateAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def put(self, request, pk):
        order = get_object_or_404(Order, pk=pk)
        serializer = OrderSerializer(order, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class OrderPartialUpdateAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def patch(self, request, pk):
        order = get_object_or_404(Order, pk=pk)
        serializer = OrderSerializer(order, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class OrderDeleteAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def delete(self, request, pk):
        order = get_object_or_404(Order, pk=pk)
        order.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

from rest_framework import serializers
from .models import Order
from product.models import Product

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['id','user','user_name','email','address','product','product_quantity','created_at']
        read_only_fields = ['id','created_at','user']

    def validate(self, data):
        product = data.get('product')
        qty = data.get('product_quantity')
        if product and qty:
            if qty <= 0:
                raise serializers.ValidationError("Quantity must be at least 1.")
            if qty > product.quantity:
                raise serializers.ValidationError(f"Only {product.quantity} items left in stock.")
        return data

    def create(self, validated_data):
        product = validated_data['product']
        qty = validated_data['product_quantity']
        # deduct stock atomically (simple approach)
        if qty > product.quantity:
            raise serializers.ValidationError(f"Only {product.quantity} items left.")
        product.quantity -= qty
        product.save()
        return super().create(validated_data)

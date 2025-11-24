from rest_framework import serializers
from .models import Sale, SaleItem
from products.models import Product

class SaleItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = SaleItem
        fields = "__all__"

class SaleSerializer(serializers.ModelSerializer):
    items = SaleItemSerializer(many=True)

    class Meta:
        model = Sale
        fields = ["id", "user", "customer_name", "total", "created_at", "items"]

    def create(self, validated_data):
        items_data = validated_data.pop("items")
        sale = Sale.objects.create(**validated_data)
        
        total = 0

        for item in items_data:
            product = Product.objects.get(id=item["product"].id)

            if product.stock < item["quantity"]:
                raise serializers.ValidationError("No hay suficiente stock")

            product.stock -= item["quantity"]
            product.save()

            SaleItem.objects.create(sale=sale, **item)
            total += item["price"] * item["quantity"]

        sale.total = total
        sale.save()
        return sale

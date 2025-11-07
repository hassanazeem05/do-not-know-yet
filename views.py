from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Store, Product, Order
from django.contrib.auth.models import User
from rest_framework import serializers

# Simple serializers
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']

class StoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'

# ViewSets
class StoreViewSet(viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    @action(detail=True, methods=['post'])
    def pay_fee(self, request, pk=None):
        order = self.get_object()
        order.calculate_fee()
        order.seller_paid = True
        order.save()
        return Response({'message': 'Seller fee paid', 'fee': order.fee})

    @action(detail=True, methods=['post'])
    def confirm_order(self, request, pk=None):
        order = self.get_object()
        if not order.seller_paid:
            return Response({'error': 'Pay the seller fee first'}, status=400)
        order.confirmed = True
        order.save()
        return Response({'message': 'Order confirmed'})

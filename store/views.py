from django.db.models import Count
from django.db import transaction
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.generics import ListCreateAPIView
from rest_framework.generics import RetrieveUpdateDestroyAPIView
from .models import Product, Order
from .serializers import ProductSerializer

# 1. VIEW TO LIST ALL PRODUCTS AND ADD NEW ONES
@method_decorator(csrf_exempt, name='dispatch')
class ProductListView(ListCreateAPIView):
    # annotate(total_orders=Count('order')) creates the 'total_orders' field for the dashboard
    queryset = Product.objects.annotate(total_orders=Count('order')).all().order_by('id')
    serializer_class = ProductSerializer

# 2. VIEW TO HANDLE THE "BUY" BUTTON (STRATEGIC LOCKING)
@method_decorator(csrf_exempt, name='dispatch')
class PurchaseView(APIView):
    def post(self, request, product_id):
        try:
            with transaction.atomic():
                # select_for_update() prevents two people from buying the same last item
                product = Product.objects.select_for_update().get(id=product_id)
                
                if product.stock_count > 0:
                    # Create the record of sale
                    Order.objects.create(product=product)
                    
                    # Decrease the stock
                    product.stock_count -= 1
                    product.save()
                    
                    return Response({"message": "Purchase successful"}, status=status.HTTP_201_CREATED)
                
                return Response({"error": "Out of stock"}, status=status.HTTP_409_CONFLICT)
        
        except Product.DoesNotExist:
            return Response({"error": "Product not found"}, status=status.HTTP_404_NOT_FOUND)
        
@method_decorator(csrf_exempt, name='dispatch')
class ProductDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

# 3. VIEW TO RESET EVERYTHING (FOR TESTING)
@method_decorator(csrf_exempt, name='dispatch')
class ResetStoreView(APIView):
    def post(self, request):
        with transaction.atomic():
            Order.objects.all().delete()
            # This resets your specific test products
            Product.objects.all().update(stock_count=10) 
        return Response({"message": "Store reset!"})
    
# store/views.py

@method_decorator(csrf_exempt, name='dispatch')
class UpdateStockView(APIView):
    def post(self, request, product_id):
        new_stock = request.data.get('stock_count')
        try:
            product = Product.objects.get(id=product_id)
            product.stock_count = int(new_stock) # Set the bulk amount
            product.save()
            return Response({"message": f"Stock updated to {new_stock}"}, status=status.HTTP_200_OK)
        except (Product.DoesNotExist, ValueError, TypeError):
            return Response({"error": "Invalid Product ID or Stock value"}, status=status.HTTP_400_BAD_REQUEST)
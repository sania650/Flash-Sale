
from django.db import transaction, OperationalError
from django.core.exceptions import ValidationError
from .models import Product, Order
from rest_framework.exceptions import APIException

class ConflictError(APIException):
    status_code = 409
    default_detail = 'Item is currently being processed or out of stock.'

def process_purchase(product_id):
    
    with transaction.atomic():
         
        product = Product.objects.select_for_update().get(id=product_id)
        
        if product.stock_count <= 0:
            raise ConflictError("Out of stock")

        
        order = Order.objects.create(product=product, status='PENDING')
        
        
        order.status = 'PROCESSING'
        order.save()
        
        product.stock_count -= 1
        product.save()
        
        order.status = 'COMPLETED'
        order.save()
        
        return order
    
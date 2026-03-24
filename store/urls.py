from django.urls import path

from .views import ProductListView, PurchaseView, ResetStoreView, UpdateStockView, ProductDetailView

urlpatterns = [
    path('products/', ProductListView.as_view(), name='product-list'),
    path('purchase/<int:product_id>/', PurchaseView.as_view(), name='purchase'),
    path('reset/', ResetStoreView.as_view(), name='reset-store'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product-detail'),
    path('update-stock/<int:product_id>/', UpdateStockView.as_view(), name='update-stock'),
]
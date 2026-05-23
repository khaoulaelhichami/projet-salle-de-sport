from django.urls import path
from .views import (
    CategoryListCreateView, CategoryDetailView,
    ProductListCreateView, ProductDetailView,
    FeaturedProductsView, AdminProductListView,
)

urlpatterns = [
    path('categories/', CategoryListCreateView.as_view(), name='category_list'),
    path('categories/<int:id>/', CategoryDetailView.as_view(), name='category_detail'),
    path('', ProductListCreateView.as_view(), name='product_list'),
    path('<int:id>/', ProductDetailView.as_view(), name='product_detail'),
    path('featured/', FeaturedProductsView.as_view(), name='featured_products'),
    path('admin/all/', AdminProductListView.as_view(), name='admin_product_list'),
]

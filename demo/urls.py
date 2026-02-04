from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProductListView.as_view(), name='product_list'),
    path('product/<int:pk>/', views.ProductDetailView.as_view(), name='product_detail'),
    path('submit/', views.ProductCreateView.as_view(), name='product_create'),
    path('api/products/', views.product_api, name='product_api'),
]
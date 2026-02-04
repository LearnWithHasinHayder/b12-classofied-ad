from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'products', views.ProductViewSet, basename='product')
router.register(r'admin-products', views.AdminProductViewSet, basename='admin-product')
router.register(r'stats', views.ProductStatsViewSet, basename='stats')

urlpatterns = [
    path('', views.ProductListView.as_view(), name='product_list'),
    path('product/<int:pk>/', views.ProductDetailView.as_view(), name='product_detail'),
    path('submit/', views.ProductCreateView.as_view(), name='product_create'),
    path('api/', include(router.urls), name='product_api'),
]
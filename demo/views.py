from django.views.generic import ListView, CreateView, DetailView
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Q, Count
from rest_framework import viewsets
from rest_framework.response import Response
from .models import Product
from .forms import ProductForm
from .serializers import ProductSerializer

class ProductListView(ListView):
    model = Product
    template_name = 'demo/product_list.html'
    context_object_name = 'products'
    paginate_by = 12

    def get_queryset(self):
        queryset = Product.objects.filter(is_approved=True).order_by('-id')
        
        # Filter by category
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category=category)
            
        # Search filter
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(item_name__icontains=query) | 
                Q(description__icontains=query)
            )
        return queryset

class ProductDetailView(DetailView):
    model = Product
    template_name = 'demo/product_detail.html'
    context_object_name = 'product'
    
    def get_queryset(self):
        return Product.objects.filter(is_approved=True)

class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'demo/product_form.html'
    success_url = reverse_lazy('product_list')

    def form_valid(self, form):
        messages.success(self.request, "Your ad has been submitted successfully and is pending approval.")
        return super().form_valid(form)
    
class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Standard Read-Only ViewSet for public access.
    Only allows listing and retrieving specific items.
    """
    serializer_class = ProductSerializer

    def get_queryset(self):
        queryset = Product.objects.filter(is_approved=True).order_by('-id')
        
        category = self.request.query_params.get('category')
        if category:
            queryset = queryset.filter(category=category)
            
        q = self.request.query_params.get('q')
        if q:
            queryset = queryset.filter(
                Q(item_name__icontains=q) | 
                Q(description__icontains=q)
            )
            
        return queryset

class AdminProductViewSet(viewsets.ModelViewSet):
    """
    Full CRUD ViewSet demonstrating Create, Read, Update, Delete operations.
    In a real application, this would be protected by permissions (e.g., IsAdminUser).
    This allows accessing ALL products, including unapproved ones.
    """
    queryset = Product.objects.all().order_by('-id')
    serializer_class = ProductSerializer

class ProductStatsViewSet(viewsets.ViewSet):
    """
    A custom ViewSet that doesn't rely on standard Model CRUD.
    Demonstrates returning arbitrary data structures.
    Endpoint: /api/stats/
    """
    def list(self, request):
        total_products = Product.objects.count()
        approved_products = Product.objects.filter(is_approved=True).count()
        pending_products = Product.objects.filter(is_approved=False).count()
        
        # Count by category
        category_counts = Product.objects.values('category').annotate(count=Count('id'))
        
        return Response({
            'system_status': 'online',
            'counts': {
                'total': total_products,
                'approved': approved_products,
                'pending': pending_products,
            },
            'categories': category_counts
        })
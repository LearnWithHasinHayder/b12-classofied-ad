from django.views.generic import ListView, CreateView, DetailView
from django.urls import reverse_lazy
from django.http import JsonResponse
from django.contrib import messages
from django.db.models import Q
from .models import Product
from .forms import ProductForm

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

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # total products that match current filters (across all pages)
        context['product_count'] = self.get_queryset().count()
        return context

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

def product_api(request):
    products = Product.objects.filter(is_approved=True).order_by('-id')
    data = []
    for product in products:
        item = {
            'id': product.id,
            'seller_name': product.seller_name,
            'item_name': product.item_name,
            'description': product.description,
            'price': float(product.price),
            'category': product.category,
            'image_url': product.image.url if product.image else None,
            'created_at': product.created_at.isoformat()
        }
        data.append(item)
    return JsonResponse({'products': data})
from .models import Product

def categories(request):
    return {
        'categories': Product.Category.choices
    }

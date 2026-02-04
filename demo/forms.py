from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['seller_name', 'seller_email', 'item_name', 'description', 'price', 'category', 'image']
        widgets = {
            'seller_name': forms.TextInput(attrs={'class': 'form-input-style', 'placeholder': 'Your Name'}),
            'seller_email': forms.EmailInput(attrs={'class': 'form-input-style', 'placeholder': 'name@example.com'}),
            'item_name': forms.TextInput(attrs={'class': 'form-input-style', 'placeholder': 'Item Name'}),
            'description': forms.Textarea(attrs={'class': 'form-input-style', 'rows': 4, 'placeholder': 'Describe your item...'}),
            'price': forms.NumberInput(attrs={'class': 'form-input-style', 'placeholder': '0.00'}),
            'category': forms.Select(attrs={'class': 'form-input-style'}),
            'image': forms.FileInput(attrs={'class': 'form-file-input-style'}),
        }

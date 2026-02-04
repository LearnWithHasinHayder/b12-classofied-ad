from django.db import models
from django.utils.translation import gettext_lazy as _

class Product(models.Model):
    class Category(models.TextChoices):
        ELECTRONICS = 'electronics', _('Electronics')
        ACCESSORIES = 'accessories', _('Accessories')
        LAPTOPS = 'laptops', _('Laptops')
        COMPUTERS = 'computers', _('Computers')
        PHONES = 'phones', _('Mobile Phones')
        FURNITURE = 'furniture', _('Furniture')
        CLOTHING = 'clothing', _('Clothing')
        OTHERS = 'others', _('Others')

    seller_name = models.CharField(max_length=100)
    seller_email = models.EmailField()
    item_name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=50, choices=Category.choices, default=Category.OTHERS)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-id']

    def __str__(self):
        return f"{self.item_name} ({self.get_category_display()})"
import os
import sys
import random
import django

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from demo.models import Product

CATEGORIES = [choice[0] for choice in Product.Category.choices]
ADJECTIVES = ['New', 'Used', 'Vintage', 'Refurbished', 'Premium', 'Budget', 'High-end', 'Custom', 'Rare', 'Generic']
NOUNS = {
    'electronics': ['Camera', 'Headphones', 'Speaker', 'Drone', 'Projector', 'Tablet'],
    'accessories': ['Charger', 'Case', 'Cable', 'Mouse', 'Keyboard', 'Stand'],
    'laptops': ['MacBook Pro', 'Dell XPS', 'ThinkPad', 'Chromebook', 'Gaming Laptop'],
    'computers': ['Desktop PC', 'iMac', 'Workstation', 'Mini PC', 'Server'],
    'phones': ['iPhone 15', 'Galaxy S24', 'Pixel 8', 'OnePlus', 'Sony Xperia'],
    'furniture': ['Desk', 'Chair', 'Sofa', 'Table', 'Bookshelf', 'Lamp'],
    'clothing': ['Jacket', 'T-Shirt', 'Jeans', 'Sneakers', 'Hat'],
    'others': ['Guitar', 'Bicycle', 'Tool Set', 'Book', 'Painting']
}

NAMES = ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'Grace', 'Henry', 'Ivy', 'Jack']

def generate_products(n=50):
    print(f"Generating {n} products...")
    Product.objects.all().delete()
    
    products = []
    for _ in range(n):
        category = random.choice(CATEGORIES)
        item_noun = random.choice(NOUNS.get(category, NOUNS['others']))
        item_adj = random.choice(ADJECTIVES)
        item_name = f"{item_adj} {item_noun}"
        
        seller = random.choice(NAMES)
        
        product = Product(
            seller_name=f"{seller} Smith",
            seller_email=f"{seller.lower()}@example.com",
            item_name=item_name,
            description=f"This is a great {item_name.lower()}. It is in excellent condition and works perfectly. Contact me for more details.",
            price=random.uniform(10.0, 2000.0),
            category=category,
            is_approved=random.random() > 0.1,  # 90% chance of being approved
        )
        products.append(product)
    
    Product.objects.bulk_create(products)
    print("Done!")

if __name__ == "__main__":
    generate_products()

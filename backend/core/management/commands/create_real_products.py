import random
from decimal import Decimal
from django.core.management.base import BaseCommand
from django.template.defaultfilters import slugify
from core.models import Category, Product

# Real product data
REAL_PRODUCTS = [
    {
        "title": "Wireless Bluetooth Headphones",
        "summary": "High-quality wireless headphones with noise cancellation and 30-hour battery life.",
        "description": "Experience crystal-clear sound with our premium wireless Bluetooth headphones. Features active noise cancellation, comfortable over-ear design, and up to 30 hours of battery life. Perfect for music lovers and professionals.",
        "price": Decimal("99.99"),
        "compare_price": Decimal("149.99"),
        "sku": "WBH-001",
        "stock_quantity": 50,
        "weight": Decimal("0.3"),
        "dimensions": "20x18x8",
    },
    {
        "title": "Smart Fitness Watch",
        "summary": "Advanced fitness tracking watch with heart rate monitor and GPS.",
        "description": "Track your fitness goals with our smart fitness watch. Monitor heart rate, steps, calories burned, and sleep patterns. Water-resistant design with GPS tracking for outdoor activities.",
        "price": Decimal("199.99"),
        "compare_price": Decimal("299.99"),
        "sku": "SFW-002",
        "stock_quantity": 30,
        "weight": Decimal("0.05"),
        "dimensions": "4x4x1",
    },
    {
        "title": "Professional Camera Lens",
        "summary": "High-quality 50mm f/1.8 lens for professional photography.",
        "description": "Capture stunning photos with our professional 50mm f/1.8 lens. Perfect for portraits, street photography, and low-light conditions. Compatible with most DSLR cameras.",
        "price": Decimal("299.99"),
        "compare_price": Decimal("399.99"),
        "sku": "PCL-003",
        "stock_quantity": 25,
        "weight": Decimal("0.4"),
        "dimensions": "7x7x5",
    },
    {
        "title": "Ergonomic Office Chair",
        "summary": "Comfortable ergonomic office chair with lumbar support and adjustable height.",
        "description": "Work in comfort with our ergonomic office chair. Features adjustable lumbar support, height adjustment, and breathable mesh back. Perfect for long work sessions.",
        "price": Decimal("249.99"),
        "compare_price": Decimal("349.99"),
        "sku": "EOC-004",
        "stock_quantity": 20,
        "weight": Decimal("15.0"),
        "dimensions": "60x60x120",
    },
    {
        "title": "Mechanical Gaming Keyboard",
        "summary": "RGB backlit mechanical keyboard with customizable keys and gaming features.",
        "description": "Enhance your gaming experience with our mechanical gaming keyboard. Features RGB backlighting, customizable macro keys, and tactile switches for precise control.",
        "price": Decimal("129.99"),
        "compare_price": Decimal("179.99"),
        "sku": "MGK-005",
        "stock_quantity": 40,
        "weight": Decimal("1.2"),
        "dimensions": "45x15x3",
    },
    {
        "title": "Portable Power Bank",
        "summary": "High-capacity 20000mAh power bank with fast charging and multiple ports.",
        "description": "Keep your devices charged on the go with our high-capacity power bank. Features fast charging technology, multiple USB ports, and LED battery indicator.",
        "price": Decimal("49.99"),
        "compare_price": Decimal("79.99"),
        "sku": "PPB-006",
        "stock_quantity": 100,
        "weight": Decimal("0.5"),
        "dimensions": "15x8x2",
    },
    {
        "title": "Smart Home Security Camera",
        "summary": "WiFi security camera with night vision and mobile app control.",
        "description": "Monitor your home with our smart security camera. Features 1080p HD recording, night vision, two-way audio, and mobile app control. Easy installation and setup.",
        "price": Decimal("79.99"),
        "compare_price": Decimal("119.99"),
        "sku": "SHSC-007",
        "stock_quantity": 35,
        "weight": Decimal("0.3"),
        "dimensions": "8x8x6",
    },
    {
        "title": "Premium Coffee Maker",
        "summary": "Programmable coffee maker with built-in grinder and thermal carafe.",
        "description": "Brew the perfect cup of coffee with our premium coffee maker. Features built-in burr grinder, programmable settings, and thermal carafe to keep coffee hot for hours.",
        "price": Decimal("159.99"),
        "compare_price": Decimal("219.99"),
        "sku": "PCM-008",
        "stock_quantity": 15,
        "weight": Decimal("3.5"),
        "dimensions": "25x20x35",
    },
    {
        "title": "Yoga Mat Pro",
        "summary": "Non-slip yoga mat with carrying strap and alignment lines.",
        "description": "Practice yoga with confidence using our professional yoga mat. Features non-slip surface, alignment lines for proper positioning, and includes carrying strap.",
        "price": Decimal("39.99"),
        "compare_price": Decimal("59.99"),
        "sku": "YMP-009",
        "stock_quantity": 60,
        "weight": Decimal("1.8"),
        "dimensions": "180x60x0.6",
    },
    {
        "title": "Wireless Charging Pad",
        "summary": "Fast wireless charging pad compatible with all Qi-enabled devices.",
        "description": "Charge your devices wirelessly with our fast charging pad. Compatible with all Qi-enabled smartphones and devices. Sleek design with LED charging indicator.",
        "price": Decimal("29.99"),
        "compare_price": Decimal("49.99"),
        "sku": "WCP-010",
        "stock_quantity": 80,
        "weight": Decimal("0.2"),
        "dimensions": "10x10x1",
    },
]

REAL_CATEGORIES = [
    {"name": "Electronics", "description": "Latest electronic devices and gadgets"},
    {"name": "Computers & Accessories", "description": "Computer hardware and accessories"},
    {"name": "Home & Garden", "description": "Home improvement and garden supplies"},
    {"name": "Sports & Fitness", "description": "Sports equipment and fitness gear"},
    {"name": "Health & Beauty", "description": "Health and beauty products"},
    {"name": "Books & Media", "description": "Books, movies, and digital media"},
    {"name": "Clothing & Fashion", "description": "Fashion and clothing for all ages"},
    {"name": "Automotive", "description": "Car accessories and automotive supplies"},
    {"name": "Toys & Games", "description": "Toys, games, and entertainment"},
    {"name": "Office Supplies", "description": "Office equipment and supplies"},
]


class Command(BaseCommand):
    help = "Create real product categories and products"

    def add_arguments(self, parser):
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Clear existing products and categories before creating new ones",
        )

    def handle(self, *args, **options):
        if options["clear"]:
            self.stdout.write("Clearing existing products and categories...")
            Product.objects.all().delete()
            Category.objects.all().delete()

        # Create categories
        self.stdout.write("Creating categories...")
        categories = []
        for cat_data in REAL_CATEGORIES:
            category, created = Category.objects.get_or_create(
                name=cat_data["name"],
                defaults={
                    "slug": slugify(cat_data["name"]),
                    "description": cat_data["description"],
                    "image": "categories/default.png",
                },
            )
            categories.append(category)
            if created:
                self.stdout.write(f"Created category: {category.name}")

        # Create products
        self.stdout.write("Creating products...")
        for product_data in REAL_PRODUCTS:
            # Assign random category
            category = random.choice(categories)
            
            product, created = Product.objects.get_or_create(
                title=product_data["title"],
                defaults={
                    "slug": slugify(product_data["title"]),
                    "summary": product_data["summary"],
                    "description": product_data["description"],
                    "price": product_data["price"],
                    "compare_price": product_data["compare_price"],
                    "sku": product_data["sku"],
                    "stock_quantity": product_data["stock_quantity"],
                    "weight": product_data["weight"],
                    "dimensions": product_data["dimensions"],
                    "categories": category,
                    "image": "products/default.png",
                    "status": "active",
                },
            )
            if created:
                self.stdout.write(f"Created product: {product.title}")

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully created {len(categories)} categories and {len(REAL_PRODUCTS)} products"
            )
        )

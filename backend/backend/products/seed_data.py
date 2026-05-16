from products.models import Product, Store, Price
import random

# -------- STORES -------- #
amazon, _ = Store.objects.get_or_create(name="Amazon", website="https://amazon.in")
flipkart, _ = Store.objects.get_or_create(name="Flipkart", website="https://flipkart.com")
croma, _ = Store.objects.get_or_create(name="Croma", website="https://croma.com")

stores = [amazon, flipkart, croma]

# -------- PRODUCTS LIST (50+) -------- #
products_data = [

# Mobiles (15)
("iPhone 14", "Apple"),
("iPhone 13", "Apple"),
("Samsung Galaxy S23", "Samsung"),
("Samsung Galaxy A54", "Samsung"),
("OnePlus 11", "OnePlus"),
("OnePlus Nord CE3", "OnePlus"),
("Redmi Note 12", "Xiaomi"),
("Redmi Note 11", "Xiaomi"),
("Realme Narzo 60", "Realme"),
("Realme 11 Pro", "Realme"),
("Vivo V27", "Vivo"),
("Vivo T1", "Vivo"),
("Oppo F21 Pro", "Oppo"),
("Oppo Reno 8", "Oppo"),
("Google Pixel 7", "Google"),

# Laptops (10)
("Dell Inspiron 15", "Dell"),
("HP Pavilion x360", "HP"),
("Lenovo IdeaPad Slim 3", "Lenovo"),
("ASUS VivoBook 14", "ASUS"),
("Acer Aspire 7", "Acer"),
("MacBook Air M1", "Apple"),
("MacBook Air M2", "Apple"),
("MSI GF63 Thin", "MSI"),
("Lenovo Legion 5", "Lenovo"),
("HP Victus", "HP"),

# Earbuds (10)
("boAt Airdopes 141", "boAt"),
("Realme Buds Air 5", "Realme"),
("OnePlus Buds Z2", "OnePlus"),
("Noise Buds VS104", "Noise"),
("JBL Tune 230NC", "JBL"),
("Sony WF-C500", "Sony"),
("Apple AirPods 2", "Apple"),
("Apple AirPods Pro", "Apple"),
("Boult Audio X1", "Boult"),
("Oppo Enco Air 2", "Oppo"),

# TVs (5)
("Mi Smart TV 43", "Xiaomi"),
("Samsung Crystal 4K TV", "Samsung"),
("LG UHD TV", "LG"),
("Sony Bravia 55", "Sony"),
("OnePlus Y Series TV", "OnePlus"),

# Smartwatches (5)
("Noise ColorFit Pro 4", "Noise"),
("Fire-Boltt Ninja", "Fire-Boltt"),
("boAt Xtend", "boAt"),
("Amazfit Bip U", "Amazfit"),
("Realme Watch 3", "Realme"),

# Cameras (5)
("Canon EOS 1500D", "Canon"),
("Nikon D3500", "Nikon"),
("Sony Alpha A6000", "Sony"),
("Fujifilm X-T200", "Fujifilm"),
("GoPro Hero 11", "GoPro"),

# Others (5)
("PlayStation 5", "Sony"),
("Xbox Series X", "Microsoft"),
("Logitech Wireless Mouse", "Logitech"),
("HP Mechanical Keyboard", "HP"),
("Samsung T7 SSD", "Samsung"),
]

# -------- INSERT DATA -------- #
for name, brand in products_data:

    product, created = Product.objects.get_or_create(
        name=name,
        defaults={
            "brand": brand,
            "description": f"{name} - Best {brand} product",
            "image": "https://via.placeholder.com/150"
        }
    )

    # Add prices for each store
    for store in stores:
        Price.objects.update_or_create(
            product=product,
            store=store,
            defaults={
                "price": random.randint(1000, 100000),
                "product_link": "https://example.com/product"
            }
        )

print("✅ 50+ Products with prices added successfully!")
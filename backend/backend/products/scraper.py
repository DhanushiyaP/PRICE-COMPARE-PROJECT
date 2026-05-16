import requests
from bs4 import BeautifulSoup
from .models import Price


# Headers to avoid blocking
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}


# AMAZON SCRAPER
def get_amazon_price(url):
    try:
        response = requests.get(url, headers=HEADERS)

        soup = BeautifulSoup(response.content, "lxml")

        price = soup.find("span", {"class": "a-price-whole"})

        if price:
            return price.text.replace(",", "").strip()
        else:
            return None

    except Exception as e:
        print("Amazon scraping error:", e)
        return None


# FLIPKART SCRAPER
def get_flipkart_price(url):
    try:
        response = requests.get(url, headers=HEADERS)

        soup = BeautifulSoup(response.content, "lxml")

        price = soup.find("div", {"class": "_30jeq3 _16Jk6d"})

        if price:
            return price.text.replace("₹", "").replace(",", "").strip()
        else:
            return None

    except Exception as e:
        print("Flipkart scraping error:", e)
        return None
    
def get_croma_price(url):

    response = requests.get(url, headers=HEADERS)

    soup = BeautifulSoup(response.content, "lxml")

    price = soup.find("span", {"class": "amount"})

    if price:
        return price.text
    return None

# UPDATE ALL PRICES IN DATABASE
def update_all_prices():

    prices = Price.objects.all()

    for item in prices:

        store_name = item.store.name.lower()
        url = item.product_link

        new_price = None

        if "amazon" in store_name:
            new_price = get_amazon_price(url)

        elif "flipkart" in store_name:
            new_price = get_flipkart_price(url)
        elif "croma" in store_name:
            new_price = get_croma_price(url)

        if new_price:

            item.price = float(new_price)
            item.save()

            print(f"Updated {item.product.name} price from {item.store.name} → ₹{new_price}")

        else:
            print(f"Could not update price for {item.product.name}")
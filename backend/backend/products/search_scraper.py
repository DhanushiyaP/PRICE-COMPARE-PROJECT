import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# ---------------- EBAY ---------------- #
def search_ebay(query):
    url = f"https://www.ebay.com/sch/i.html?_nkw={query}"
    res = requests.get(url, headers=HEADERS)

    soup = BeautifulSoup(res.text, "html.parser")
    results = []

    items = soup.select(".s-item")

    for item in items[:5]:
        name = item.select_one(".s-item__title")
        price = item.select_one(".s-item__price")
        link = item.select_one("a.s-item__link")

        if name and price and link:
            try:
                price_value = price.text.replace("$", "").split()[0]
                price_value = float(price_value)
            except:
                continue

            results.append({
                "name": name.text.strip(),
                "price": price_value,
                "link": link["href"],
                "store": "eBay"
            })

    return results


# ---------------- OLX ---------------- #
def search_olx(query):
    url = f"https://www.olx.in/items/q-{query}"
    res = requests.get(url, headers=HEADERS)

    soup = BeautifulSoup(res.text, "html.parser")
    results = []

    items = soup.select("li.EIR5N")

    for item in items[:5]:
        name = item.select_one("span._2tW1I")
        price = item.select_one("span._89yzn")
        link = item.select_one("a")

        if name and price and link:
            try:
                price_value = price.text.replace("₹", "").replace(",", "")
                price_value = float(price_value)
            except:
                continue

            results.append({
                "name": name.text.strip(),
                "price": price_value,
                "link": "https://www.olx.in" + link["href"],
                "store": "OLX"
            })

    return results


# ---------------- ALIEXPRESS ---------------- #
def search_aliexpress(query):
    url = f"https://www.aliexpress.com/wholesale?SearchText={query}"
    res = requests.get(url, headers=HEADERS)

    soup = BeautifulSoup(res.text, "html.parser")
    results = []

    items = soup.select("div._12A8D")

    for item in items[:5]:
        name = item.select_one("a._3t7zg")
        price = item.select_one("div._12A8D span")
        link = item.select_one("a")

        if name and price and link:
            try:
                price_value = price.text.replace("$", "").strip()
                price_value = float(price_value)
            except:
                continue

            results.append({
                "name": name.text.strip(),
                "price": price_value,
                "link": "https:" + link["href"],
                "store": "AliExpress"
            })

    return results


# ---------------- COMBINED ---------------- #
def search_all(query):
    data = []
    
    try:
        data.extend(search_ebay(query))
    except:
        print("eBay failed")

    try:
        data.extend(search_olx(query))
    except:
        print("OLX failed")

    try:
        data.extend(search_aliexpress(query))
    except:
        print("AliExpress failed")

    return data
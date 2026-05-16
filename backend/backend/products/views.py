from django.contrib.auth.models import User
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Product, Store, Price, Review
from .serializers import ProductSerializer, StoreSerializer, PriceSerializer


@api_view(["POST"])
def signup(request):
    username = request.data.get("username")
    password = request.data.get("password")

    if User.objects.filter(username=username).exists():
        return Response({"error": "User already exists"})

    User.objects.create_user(username=username, password=password)
    return Response({"message": "User created successfully"})


@api_view(["POST"])
def add_review(request):
    username = request.data.get("username")
    product_id = request.data.get("product_id")
    comment = request.data.get("comment")
    is_like = request.data.get("is_like")

    if not username or not product_id:
        return Response({"error": "Missing data"})

    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return Response({"error": "Invalid product"})

    Review.objects.create(
        username=username,
        product=product,
        comment=comment or "",
        is_like=is_like
    )

    likes = Review.objects.filter(product=product, is_like=True).count()
    dislikes = Review.objects.filter(product=product, is_like=False).count()

    reviews = Review.objects.filter(product=product).values(
        "username", "comment", "is_like"
    )

    return Response({
        "likes": likes,
        "dislikes": dislikes,
        "reviews": list(reviews)
    })


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def list(self, request):
        products = Product.objects.all()
        data = []

        for product in products:
            likes = Review.objects.filter(product=product, is_like=True).count()
            dislikes = Review.objects.filter(product=product, is_like=False).count()

            reviews = Review.objects.filter(product=product).values(
                "username", "comment", "is_like"
            )

            data.append({
                "id": product.id,
                "name": product.name,
                "brand": product.brand,
                "image": product.image,
                "total_likes": likes,
                "total_dislikes": dislikes,
                "trust_percentage": int((likes / (likes + dislikes)) * 100) if (likes + dislikes) > 0 else 0,
                "reviews": list(reviews),
                "prices": [
                    {
                        "price": p.price,
                        "store": {"name": p.store.name},
                        "product_link": p.product_link
                    }
                    for p in product.prices.all()
                ]
            })

        return Response(data)


class StoreViewSet(viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreSerializer


class PriceViewSet(viewsets.ModelViewSet):
    queryset = Price.objects.all()
    serializer_class = PriceSerializer


@api_view(["POST"])
def search_products(request):
    return Response({"message": "Search API placeholder"})
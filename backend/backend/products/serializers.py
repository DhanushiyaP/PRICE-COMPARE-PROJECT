from rest_framework import serializers
from .models import Product, Price, Review, Store


class StoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = '__all__'


class PriceSerializer(serializers.ModelSerializer):
    store = StoreSerializer()

    class Meta:
        model = Price
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class ProductSerializer(serializers.ModelSerializer):
    prices = PriceSerializer(many=True, read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)

    total_likes = serializers.SerializerMethodField()
    total_dislikes = serializers.SerializerMethodField()
    trust_percentage = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = '__all__'

    def get_total_likes(self, obj):
        return obj.reviews.filter(is_like=True).count()

    def get_total_dislikes(self, obj):
        return obj.reviews.filter(is_like=False).count()

    def get_trust_percentage(self, obj):
        likes = obj.reviews.filter(is_like=True).count()
        dislikes = obj.reviews.filter(is_like=False).count()

        total = likes + dislikes
        return int((likes / total) * 100) if total > 0 else 0
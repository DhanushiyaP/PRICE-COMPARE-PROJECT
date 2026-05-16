from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    signup,
    add_review,
    search_products,
    ProductViewSet,
    StoreViewSet,
    PriceViewSet
)

router = DefaultRouter()
router.register(r'products', ProductViewSet)
router.register(r'stores', StoreViewSet)
router.register(r'prices', PriceViewSet)

urlpatterns = [
    path('', include(router.urls)),

    path('signup/', signup),
    path('add-review/', add_review),
    path('search/', search_products),
]
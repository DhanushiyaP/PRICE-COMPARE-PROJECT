from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


def home(request):
    return HttpResponse("API Running ✅")


urlpatterns = [
    path('admin/', admin.site.urls),

    # 🔥 MAIN API
    path('api/', include('products.urls')),

    # 🔐 AUTH
    path('api/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('', home),
]
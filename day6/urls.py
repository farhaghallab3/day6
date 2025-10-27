from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),

    # JWT
    path('api/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # apps APIs
    path('api/products/', include('product.api_urls')),
    path('api/orders/', include('order.api_urls')),
    path('api/auth/', include('authentication.urls')),  # signup endpoint below
]

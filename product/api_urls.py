from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProductListAPIView.as_view(), name='product_list'),      # GET
    path('create/', views.ProductCreateAPIView.as_view(), name='product_create'),  # POST
    path('<int:pk>/update/', views.ProductUpdateAPIView.as_view(), name='product_update'),  # PUT
    path('<int:pk>/partial/', views.ProductPartialUpdateAPIView.as_view(), name='product_partial'),  # PATCH
    path('<int:pk>/delete/', views.ProductDeleteAPIView.as_view(), name='product_delete'),  # DELETE
]

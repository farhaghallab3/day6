from django.urls import path
from . import views

urlpatterns = [
    path('', views.OrderListAPIView.as_view(), name='order_list'),  # GET
    path('create/', views.OrderCreateAPIView.as_view(), name='order_create'),  # POST
    path('<int:pk>/update/', views.OrderUpdateAPIView.as_view(), name='order_update'),  # PUT
    path('<int:pk>/partial/', views.OrderPartialUpdateAPIView.as_view(), name='order_partial'),  # PATCH
    path('<int:pk>/delete/', views.OrderDeleteAPIView.as_view(), name='order_delete'),  # DELETE
]

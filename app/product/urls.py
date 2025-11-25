from django.urls import path
from app.product.views import (
   ProductAPIView, ProductCreateAPIView, ProductDeleteAPIView, ProductReadAPIView, ProductUpdateAPIView
)

urlpatterns = [
    path("list-product/", ProductAPIView.as_view(), name='list-product'),
    path("create-product/", ProductCreateAPIView.as_view(), name='create-product'),
    path("product/<int:pk>/", ProductReadAPIView.as_view(), name='read-product'),
    path("product/<int:pk>/update", ProductUpdateAPIView.as_view(), name='update-product'),
    path("product/<int:pk>/delete", ProductDeleteAPIView.as_view(), name='delete-product'),
]
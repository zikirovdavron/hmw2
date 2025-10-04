from django.urls import path
from .views import (
    RegisterAPIView, LoginAPIView, LogoutAPIView,
    CategoryListCreateAPIView, CategoryDetailAPIView,
    ProductListCreateAPIView, ProductDetailAPIView,
    MyCategoriesAPIView, MyProductsAPIView, CountAPIView
)

urlpatterns = [

    path("register/", RegisterAPIView.as_view()),
    path("login/", LoginAPIView.as_view()),
    path("logout/", LogoutAPIView.as_view()),
    path("categories/", CategoryListCreateAPIView.as_view()),
    path("categories/<int:pk>/", CategoryDetailAPIView.as_view()),
    path("products/", ProductListCreateAPIView.as_view()),
    path("products/<int:pk>/", ProductDetailAPIView.as_view()),
    path("my-categories/", MyCategoriesAPIView.as_view()),
    path("my-products/", MyProductsAPIView.as_view()),
    path("count/", CountAPIView.as_view()),
]

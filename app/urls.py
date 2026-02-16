from django.urls import path
from . import views

urlpatterns = [
    path('all_products/', views.all_products, name='all_products'),
    path('oneproduct/<int:pk>/', views.oneproduct, name='oneproduct'),
    path('category_product/<str:category>/', views.category_product,name='category_product'),
]
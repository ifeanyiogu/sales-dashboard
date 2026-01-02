from django.urls import path
from .views import home, createSale, createProduct, show_analytics

urlpatterns =[
    path("", home, name="home"),
    path("create-sale", createSale, name='create_sale'),
    path("create-product", createProduct, name='create_product'),
    path('analytics', show_analytics, name='analytics')
    
]
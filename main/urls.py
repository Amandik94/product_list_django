from django.urls import path
from .views import (
    register_view,
    product_list,
    logout_view,
    login_view,
    product_create,
    product_delete
)

urlpatterns = [
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),

    path('product/', product_list, name='product_list'),
    path('product/add/', product_create, name='product_add'),
    path('product/delete/<int:pk>/', product_delete, name='product_delete'),
]

from django.urls import path
from . import views
urlpatterns = [
    path('product/<int:pk>', views.product, name='product'),
    path('products', views.products, name='products'),
    path('products/searched', views.searched, name='search'),
    path('product/<str:category_name>', views.category, name='category'),
    path('products/login', views.login_user, name='login'),
    path('products/logout', views.logout_user, name='logout'),
     path('products/register', views.register_user, name='register'),

]
from django.urls import path
from . import views
urlpatterns = [
    path('', views.cart_summary, name='cart'),
    path('add/', views.cart_add, name='add'),
    path('update/', views.cart_update, name='update'),
    path('delete/', views.cart_update, name='delete'),
    

]
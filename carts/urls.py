from django.urls import path
from .views import cart_view,add_to_cart,cart_edit,clear_cart

urlpatterns = [
    path('', cart_view, name='cart'),
    path('add_to_cart/', add_to_cart, name='add_to_cart'),
    
     path('cart_edit/<int:pk>/', cart_edit, name='cart_edit'),

     path('clear_cart/', clear_cart, name='clear_cart'),
     
   
]

from django.urls import path
from .views import  affiliate_dashboard_view, partner_dashboard_view,initialize_payment,verify_and_create_order

urlpatterns = [
    
    path('dashboard/affiliate/', affiliate_dashboard_view, name='affiliate_dashboard'),
    path('dashboard/partner/', partner_dashboard_view, name='partner_dashboard'),
    path('initialize_payment/', initialize_payment, name='initialize_payment'),
    path('verify_and_create_order/',verify_and_create_order , name='verify_and_create_order'),
    
    
]

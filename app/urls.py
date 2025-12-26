from django.urls import path
from .views import register_view, become_affiliate,user_view,get_affiliate_status,logout_view
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


urlpatterns = [
    path('register/', register_view, name='register'),
    #Return access token ad refresh token
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),


    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('affiliate/activate/', become_affiliate, name='become_affiliate'),


     path('user/', user_view, name='user_view'),

     path('affiliate/status/', get_affiliate_status, name='get_affiliate'),

    path('logout/', logout_view, name='logout_view'),
     
    
]


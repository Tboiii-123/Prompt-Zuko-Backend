from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from .serializers import RegisterSerializer, UserSerializer

from rest_framework_simplejwt.tokens import RefreshToken


@api_view(['POST'])
@permission_classes([AllowAny])
def register_view(request):
    # support ?ref=CODE OR body 'ref'

#creates a mutable dictionary of the request data so you can safely add or modify fields before sending it to the serializer.

    data = request.data.copy()
    #quert_params for getting parameters in the url,if there is any
    ref = request.query_params.get('ref') or request.data.get('ref')
    if ref:
        data['ref'] = ref

    serializer = RegisterSerializer(data=data)
    if serializer.is_valid():
        user = serializer.save()
        return Response(UserSerializer(user).data, status=201)
    
    return Response(serializer.errors, status=400)



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_view(request):
    user = request.user
    return Response({
        "id": user.id,
        "user_name": user.user_name,
        "email": user.email,
        "is_affiliate":user.is_affiliate,
        "referral_code":user.referral_code,
        "referred_by":user.referred_by,
        "is_partner": getattr(user, "is_partner", False)
    }, status=200)



#Become and affiliate
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def become_affiliate(request):
    user = request.user

    # Already affiliate
    if user.is_affiliate:
        return Response(
            {"detail": "Already affiliate", "referral_code": user.referral_code},
            status=200
        )

    
    code = user.make_affiliate()  # This should also save the user

    user.save()

    return Response(
        {"detail": "Affiliate activated", "referral_code": code},
        status=200
    )



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_affiliate_status(request):

    user =request.user

    return Response({"is_affiliate": user.is_affiliate})






@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    """
    Log out the user by blacklisting their refresh token.
    """
    try:
        refresh_token = request.data.get("refresh")
        token = RefreshToken(refresh_token)
        token.blacklist()  # Add token to blacklist
        return Response({"detail": "Logout successful"})
    except Exception as e:
        return Response({"error": str(e)}, status=400)
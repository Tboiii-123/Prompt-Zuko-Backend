from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework.response import Response
from rest_framework import status
from .models import Product



from .serializers import ProductSerializer
from decimal import Decimal




@api_view(['GET'])
@permission_classes([AllowAny])
def product_view(request):


    product =Product.objects.all()

    serializer =ProductSerializer(product, many=True)

    return Response(serializer.data, status=status.HTTP_200_OK)




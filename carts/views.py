from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

from rest_framework.response import Response
from rest_framework import status
from .models import Cart
from .serializers import CartSerializer



@api_view(["POST"])
@permission_classes([IsAuthenticated])
def add_to_cart(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)

    # Expect name and price from request
    name = request.data.get("name")
    price = request.data.get("price")

    if not name or price is None:
        return Response({"error": "Both name and price are required"}, status=400)

    # Append new item
    items = cart.items or []
    items.append({"name": name, "price": price})
    cart.items = items
    cart.save()

    return Response({"message": "Item added", "cart": cart.items})



@api_view(["GET"])
@permission_classes([IsAuthenticated])
def cart_view(request):
    # Always fetch or create cart for logged-in user
    cart, _ = Cart.objects.get_or_create(user=request.user)

    if request.method == "GET":
        serializer = CartSerializer(cart)
        return Response(serializer.data)

  
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def cart_edit(request, pk):
    cart, _ = Cart.objects.get_or_create(user=request.user)

    try:
        index = int(pk)
        if index < 0 or index >= len(cart.items):
            return Response({"error": "Invalid index"}, status=400)

        cart.items.pop(index)
        cart.save()
        return Response(status=204)

    except ValueError:
        return Response({"error": "Invalid index"}, status=400)



@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def clear_cart(request):
    """
    Clears all items in the logged-in user's cart
    """
    cart, _ = Cart.objects.get_or_create(user=request.user)
    cart.items = []  # empty the cart
    cart.save()
    return Response({"status": "Cart cleared"}, status=204)
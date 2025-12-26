from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Order
from django.conf import settings
import requests

from .serializers import OrderSerializer
from decimal import Decimal



#Gettting all orders conneectd with the user referal code
#For affiliate

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def affiliate_dashboard_view(request):
    user = request.user

    if not user.is_affiliate:
        return Response([], status=status.HTTP_200_OK)

    orders = Order.objects.filter(
        affiliate_code=user.referral_code
    ).order_by("-created_at")

    affiliate_earnings = get_affiliate_earnings(user)
    

    serializer = OrderSerializer(orders, many=True)
    return Response({
        "order":serializer.data,
        "affilate_earn":affiliate_earnings

    })


#Gettting all orders conneectd with the user referal code
#For Partner

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def partner_dashboard_view(request):
    user = request.user

    if not user.is_partner:
        return Response([], status=status.HTTP_200_OK)

    # Show all orders for now (until partner-affiliate linking is implemented)
    orders = Order.objects.all().order_by("-created_at")

    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)



def get_affiliate_earnings(user):
    # Find all orders where this user's referral code was used
    orders = Order.objects.filter(affiliate_code=user.referral_code)

    # Each product gives ₦300 commission for affiliate
    total_items = sum(len(order.items) for order in orders)
    total_affiliate_earnings = Decimal(300) * total_items

    return total_affiliate_earnings


def get_partner_earnings(user):
    orders = Order.objects.filter(user=user)  # maybe filter based on your partner logic
    total_items = sum(len(order.items) for order in orders)
    return Decimal(100) * total_items




@api_view(['POST'])
@permission_classes([IsAuthenticated])
def initialize_payment(request):
    user = request.user
    items = request.data.get("items", [])
    total = sum(Decimal(str(item["price"])) for item in items)

    # Initialize payment with Paystack
    headers = {"Authorization": f"Bearer {settings.PAYSTACK_SECRET_KEY}"}
    data = {
        "email": user.email,
        "amount": int(total * 100) , # in kobo
        "callback_url":settings.FRONTEND_URL  # redirect back to index

    }
    response = requests.post("https://api.paystack.co/transaction/initialize", headers=headers, json=data)
    result = response.json()

    if not result.get("status"):
        return Response({"error": "Payment initialization failed"}, status=400)

    return Response({
        "authorization_url": result["data"]["authorization_url"],
        "reference": result["data"]["reference"]
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def verify_and_create_order(request):
    reference = request.data.get("reference")
    items = request.data.get("items", [])
    user = request.user

    if not reference:
        return Response({"error": "Payment reference is required"}, status=status.HTTP_400_BAD_REQUEST)
    if not items:
        return Response({"error": "Items list cannot be empty"}, status=status.HTTP_400_BAD_REQUEST)

    # ✅ Step 1: Verify payment with Paystack
    headers = {"Authorization": f"Bearer {settings.PAYSTACK_SECRET_KEY}"}
    url = f"https://api.paystack.co/transaction/verify/{reference}"
    response = requests.get(url, headers=headers)
    result = response.json()

    if not result.get("data") or result["data"]["status"] != "success":
        return Response({"status": "failed", "message": "Payment verification failed"}, status=400)

    # ✅ Step 2: Calculate total amount (optional cross-check)
    total = sum(Decimal(str(item["price"])) for item in items)
    paystack_amount = Decimal(result["data"]["amount"]) / 100  # convert kobo to naira

    if total != paystack_amount:
        return Response({"error": "Amount mismatch!"}, status=status.HTTP_400_BAD_REQUEST)

    # ✅ Step 3: Create order
    order = Order.objects.create(
        user=user,
        items=items,
        amount=total,
        affiliate_code=user.referred_by,
        payment_ref=reference,
        
    )

    # Calculate commissions
    order.calculate_commissions()

    return Response({
        "status": "success",
        "message": "Payment verified and order created successfully",
        "order": OrderSerializer(order).data
    }, status=status.HTTP_201_CREATED)
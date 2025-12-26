from django.db import models
from django.conf import settings
from django.contrib.postgres.fields import JSONField  # or models.JSONField in Django 3.1+

class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    
    affiliate_code = models.CharField(max_length=32, null=True, blank=True)  # code used by buyer's referred_by
    items = models.JSONField()  # [{"name":"PDF A","price":1500}, ...]
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    payment_ref = models.CharField(max_length=255, unique=True)  # paystack ref
    created_at = models.DateTimeField(auto_now_add=True)
    affiliate_earnings = models.DecimalField(max_digits=12, decimal_places=2, default=0)  # store ₦300 per sale logic
    partner_earnings = models.DecimalField(max_digits=12, decimal_places=2, default=0)   # if partner direct

    def calculate_commissions(self):
        # business rule: assume each product price 1500 and affiliate gets 300 per product
        affiliate_total_items = len(self.items)
        self.affiliate_earnings = 300 * affiliate_total_items

        partner_total_items =len(self.items)
        self.partner_earnings =100* partner_total_items

        
        self.save()

from django.db import models
from django.conf import settings

class Cart(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    items = models.JSONField(default=list)  # [{"name":"PDF A","price":1500}, ...]
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.user.email
from django.db import models

# Create your models here.




class Product(models.Model):

    name =models.CharField(max_length=200)
    price =models.DecimalField(default=0, decimal_places=2 ,max_digits=10)

    description =models.CharField(max_length=250, default="", blank=True)
    
    


    def __str__(self):

        return self.name
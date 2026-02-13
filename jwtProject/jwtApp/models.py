from django.db import models

# Create your models here.
class Store(models.Model):
    storeName = models.CharField(max_length=100, unique=True)

    def __str__ (self):
        return self.storeName
    
class Product(models.Model):
    productName = models.CharField(max_length=100)
    storeName = models.ForeignKey(Store, on_delete=models.CASCADE)

    def __str__ (self):
        return self.productName
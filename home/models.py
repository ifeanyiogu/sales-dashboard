from django.db import models
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError

User = get_user_model()



# Create your models here.
class Ledger(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="ledger", db_index=True)
    
    def __str__(self):
        return f"{self.user.username} Ledger"
        


class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=20, decimal_places=8)
    ledger = models.ForeignKey(Ledger, on_delete=models.CASCADE, related_name="products")
    
    def __str__(self):
        return f"{self.name} N{self.price}"
    

class Sale(models.Model):
    ledger = models.ForeignKey(Ledger, on_delete=models.CASCADE, related_name="sales")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="sales")
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=20, decimal_places=8, null=True, blank=True)
    date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.ledger}  {self.product}  {self.quantity}   {self.price}"
        
    def save(self, *args, **kwargs):
        if self.product.ledger != self.ledger:
            raise ValidationError("Not Your Product")
        self.price = self.product.price * self.quantity
        super().save(*args, **kwargs)
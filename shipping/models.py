from django.db import models

class ShippingService(models.Model):
    name = models.CharField(max_length=100)                    # e.g., "Express Delivery"
    description = models.TextField()                           # Details about the service
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Price in Naira
    delivery_days = models.IntegerField()                      # Estimated days to deliver
    is_available = models.BooleanField(default=True)

    def _str_(self):
        return self.name

    class Meta:
        verbose_name_plural = "Shipping Services"
from django.db import models
import uuid

class ShippingService(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    delivery_days = models.IntegerField()
    is_available = models.BooleanField(default=True)

    def _str_(self):
        return self.name

    class Meta:
        verbose_name_plural = "Shipping Services"


class Shipment(models.Model):
    # Auto-generated unique tracking number
    tracking_number = models.CharField(
        max_length=20, 
        unique=True, 
        editable=False,
        default=uuid.uuid4().hex[:12].upper()   # Generates something like "A1B2C3D4E5F6"
    )
    
    service = models.ForeignKey(ShippingService, on_delete=models.PROTECT)
    
    # Customer details
    customer_name = models.CharField(max_length=100)
    sender_address = models.TextField()
    receiver_address = models.TextField()
    receiver_phone = models.CharField(max_length=15)
    
    # Order details
    weight = models.DecimalField(max_digits=6, decimal_places=2, help_text="Weight in kg")
    status = models.CharField(
        max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('processing', 'Processing'),
            ('shipped', 'Shipped'),
            ('in_transit', 'In Transit'),
            ('delivered', 'Delivered'),
            ('cancelled', 'Cancelled'),
        ],
        default='pending'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def _str_(self):
        return f"{self.tracking_number} - {self.customer_name}"

    class Meta:
        ordering = ['-created_at']
import random
import string
from django.db import models
from django.utils import timezone

class ShippingService(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    estimated_days = models.IntegerField(default=3)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Shipping Services"

class Shipment(models.Model):
    SERVICE_CHOICES = [
        ('standard', 'Standard'),
        ('express', 'Express'),
        ('overnight', 'Overnight'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_transit', 'In Transit'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]

    tracking_number = models.CharField(max_length=20, unique=True, editable=False)
    service = models.ForeignKey(ShippingService, on_delete=models.PROTECT)
    
    # Sender Information
    sender_name = models.CharField(max_length=200)
    sender_address = models.TextField()
    
    # Receiver Information
    receiver_name = models.CharField(max_length=200)
    receiver_address = models.TextField()
    receiver_phone = models.CharField(max_length=20)
    receiver_email = models.EmailField(blank=True, null=True)
    
    weight = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.tracking_number:
            self.tracking_number = ''.join(random.choices(string.ascii_uppercase + string.digits, k=12))
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.tracking_number} - {self.receiver_name}"

    class Meta:
        ordering = ['-created_at']

class TrackingHistory(models.Model):
    shipment = models.ForeignKey(Shipment, on_delete=models.CASCADE, related_name='history')
    status = models.CharField(max_length=20, choices=Shipment.STATUS_CHOICES)
    location = models.CharField(max_length=200)
    message = models.TextField(blank=True)
    timestamp = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.shipment.tracking_number} - {self.status} at {self.location}"

    class Meta:
        ordering = ['-timestamp']
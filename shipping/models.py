from django.db import models
import uuid
from django.utils import timezone

class ShippingService(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    estimated_days = models.IntegerField()

    def __str__(self):
        return self.name

class Shipment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('in_transit', 'In Transit'),
        ('delivered', 'Delivered'),
    ]

    tracking_number = models.CharField(max_length=20, unique=True, editable=False)
    service = models.ForeignKey(ShippingService, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField()
    receiver_name = models.CharField(max_length=100)
    receiver_address = models.TextField()
    receiver_phone = models.CharField(max_length=20)
    weight = models.DecimalField(max_digits=6, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.tracking_number} - {self.receiver_name}"

    def save(self, *args, **kwargs):
        if not self.tracking_number:
            self.tracking_number = uuid.uuid4().hex[:20].upper()
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['-created_at']
class TrackingHistory(models.Model):
    shipment = models.ForeignKey(Shipment, on_delete=models.CASCADE, related_name='history')
    status = models.CharField(max_length=20, choices=Shipment.STATUS_CHOICES)
    location = models.CharField(max_length=200)   # Global locations: "Lagos Hub", "Dubai Airport", "New York Distribution Center", etc.
    message = models.TextField(blank=True)
    timestamp = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.shipment.tracking_number} - {self.status} at {self.location}"

    class Meta:
        ordering = ['-timestamp']
from django.utils import timezone

class TrackingHistory(models.Model):
    shipment = models.ForeignKey(Shipment, on_delete=models.CASCADE, related_name='history')
    status = models.CharField(max_length=20, choices=Shipment.STATUS_CHOICES)
    location = models.CharField(max_length=200)   # e.g. "Lagos Hub", "Dubai Airport", "New York Distribution Center"
    message = models.TextField(blank=True)
    timestamp = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.shipment.tracking_number} - {self.status} at {self.location}"

    class Meta:
        ordering = ['-timestamp']
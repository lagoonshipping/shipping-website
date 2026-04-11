from django.contrib import admin
from .models import ShippingService, Shipment, TrackingHistory

@admin.register(ShippingService)
class ShippingServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'estimated_days')
    search_fields = ('name',)

@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = ('tracking_number', 'service', 'customer_name', 'receiver_name', 'status', 'created_at')
    list_filter = ('status', 'service', 'created_at')
    search_fields = ('tracking_number', 'customer_name', 'receiver_name', 'receiver_address')
    readonly_fields = ('tracking_number',)
    ordering = ('-created_at',)

    # Allow adding history directly from shipment page
    inlines = []

@admin.register(TrackingHistory)
class TrackingHistoryAdmin(admin.ModelAdmin):
    list_display = ('shipment', 'status', 'location', 'timestamp')
    list_filter = ('status', 'timestamp')
    search_fields = ('shipment__tracking_number', 'location', 'message')
    ordering = ('-timestamp',)
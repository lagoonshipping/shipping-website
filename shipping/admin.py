from django.contrib import admin
from .models import ShippingService, Shipment

@admin.register(ShippingService)
class ShippingServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'delivery_days', 'is_available')
    list_filter = ('is_available',)
    search_fields = ('name', 'description')


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = ('tracking_number', 'customer_name', 'service', 'status', 'created_at')
    list_filter = ('status', 'service', 'created_at')
    search_fields = ('tracking_number', 'customer_name', 'receiver_address')
    readonly_fields = ('tracking_number',)
    
    # This makes the service name show nicely
    def service(self, obj):
        return obj.service.name
    service.short_description = 'Service'
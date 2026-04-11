from django.contrib import admin
from .models import ShippingService, Shipment, TrackingHistory

# Make admin look clean and professional
admin.site.site_header = "ShipGlobal Admin"
admin.site.site_title = "ShipGlobal Administration"
admin.site.index_title = "Welcome to ShipGlobal Admin"

@admin.register(ShippingService)
class ShippingServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'estimated_days')
    search_fields = ('name',)

@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = ('tracking_number', 'service', 'customer_name', 'receiver_name', 'status', 'created_at')
    list_filter = ('status', 'created_at', 'service')
    search_fields = ('tracking_number', 'customer_name', 'receiver_name')
    readonly_fields = ('tracking_number', 'created_at')

@admin.register(TrackingHistory)
class TrackingHistoryAdmin(admin.ModelAdmin):
    list_display = ('shipment', 'get_status_display', 'location', 'timestamp')
    list_filter = ('status', 'timestamp')
    search_fields = ('shipment__tracking_number', 'location')
    readonly_fields = ('timestamp',)
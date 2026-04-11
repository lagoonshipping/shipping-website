from django.shortcuts import render
from .models import Shipment

def home(request):
    return render(request, 'home.html')

def track(request):
    tracking_number = request.GET.get('tracking_number') or request.POST.get('tracking_number')
    shipment = None
    history = []

    if tracking_number:
        shipment = Shipment.objects.filter(tracking_number=tracking_number).first()
        if shipment:
            history = shipment.history.all()   # This fetches the tracking history

    return render(request, 'track.html', {
        'shipment': shipment,
        'history': history,
        'tracking_number': tracking_number,
    })
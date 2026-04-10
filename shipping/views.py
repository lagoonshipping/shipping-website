from django.shortcuts import render

def home(request):
    return render(request, 'home.html')
from django.shortcuts import render, get_object_or_404
from .models import Shipment
from django.http import Http404

def track_shipment(request):
    tracking_number = None
    shipment = None
    error = None

    if request.method == 'POST':
        tracking_number = request.POST.get('tracking_number', '').strip().upper()
        if tracking_number:
            try:
                shipment = get_object_or_404(Shipment, tracking_number=tracking_number)
            except Http404:
                error = "No shipment found with this tracking number. Please check and try again."
        else:
            error = "Please enter a tracking number."

    return render(request, 'track.html', {
        'shipment': shipment,
        'tracking_number': tracking_number,
        'error': error,
    })
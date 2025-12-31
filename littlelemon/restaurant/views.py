from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Booking
from .serializers import BookingSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()   # fetch all Booking objects
    serializer_class = BookingSerializer

from django.contrib import admin
from .models import Car, Inquiry
@admin.register(Car)
class CarAdmin(admin.ModelAdmin): list_display=("make","model","year","price","mileage"); search_fields=("make","model")
@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin): list_display=("car","name","email","created_at")

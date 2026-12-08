from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("api/cars", views.api_cars, name="api_cars"),
    path("api/inquiries", views.api_inquiries, name="api_inquiries"),
    path("contact/<int:car_id>/", views.contact, name="contact"),
]

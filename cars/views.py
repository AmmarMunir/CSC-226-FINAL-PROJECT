import json
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_GET, require_POST

from .forms import InquiryForm
from .models import Car

def home(request):
    return render(request, "cars/home.html")

def contact(request, car_id):
    car = get_object_or_404(Car, pk=car_id)
    form = InquiryForm(request.POST or None, initial={"car": car})
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("home")
    return render(request, "cars/contact.html", {"car": car, "form": form})

@require_GET
def api_cars(request):
    cars = Car.objects.all()
    make = request.GET.get("make", "").strip()
    model = request.GET.get("model", "").strip()
    if make:
        cars = cars.filter(make__icontains=make)
    if model:
        cars = cars.filter(model__icontains=model)
    for field, lookup in (("year", "year__gte"), ("price", "price__lte"), ("mileage", "mileage__lte")):
        value = request.GET.get(field, "").strip()
        if value.isdigit():
            cars = cars.filter(**{lookup: int(value)})
    sort = {"price": "price", "mileage": "mileage", "year": "-year"}.get(request.GET.get("sort", ""), "id")
    listings = [{
        "id": car.id, "make": car.make, "model": car.model, "year": car.year,
        "price": car.price, "mileage": car.mileage, "body": car.body,
        "color": car.color, "drivetrain": car.drivetrain, "seller": car.seller,
        "location": car.location, "description": car.description,
        "image": "/static/car.svg",
    } for car in cars.order_by(sort)]
    return JsonResponse(listings, safe=False)

@require_POST
def api_inquiries(request):
    try:
        data = json.loads(request.body or b"{}")
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"error": "Invalid inquiry."}, status=400)
    data["car"] = data.get("car_id", "")
    form = InquiryForm(data)
    if not form.is_valid():
        return JsonResponse({"error": "Please check the contact details and try again."}, status=400)
    form.save()
    return JsonResponse({"message": "Inquiry saved in the demo database."}, status=201)

from django.shortcuts import render,redirect,get_object_or_404
from .models import Car
from .forms import InquiryForm
def home(request):
 cars=Car.objects.all(); make=request.GET.get("make","").strip(); model=request.GET.get("model","").strip()
 if make: cars=cars.filter(make__icontains=make)
 if model: cars=cars.filter(model__icontains=model)
 for f,lookup in (("year","year__gte"),("price","price__lte"),("mileage","mileage__lte")):
  v=request.GET.get(f,"").strip()
  if v.isdigit(): cars=cars.filter(**{lookup:int(v)})
 sort={"price":"price","mileage":"mileage","year":"-year"}.get(request.GET.get("sort"),"id")
 return render(request,"cars/home.html",{"cars":cars.order_by(sort),"make":make,"model":model})
def contact(request,car_id):
 car=get_object_or_404(Car,pk=car_id)
 form=InquiryForm(request.POST or None,initial={"car":car})
 if request.method=="POST" and form.is_valid(): form.save(); return redirect("home")
 return render(request,"cars/contact.html",{"car":car,"form":form})

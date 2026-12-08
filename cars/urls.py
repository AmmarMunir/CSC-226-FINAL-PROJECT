from django.urls import path
from . import views
urlpatterns=[path("",views.home,name="home"),path("contact/<int:car_id>/",views.contact,name="contact")]

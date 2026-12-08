from django.db import models
class Car(models.Model):
 make=models.CharField(max_length=80)
 model=models.CharField(max_length=80)
 year=models.PositiveIntegerField()
 price=models.PositiveIntegerField()
 mileage=models.PositiveIntegerField()
 body=models.CharField(max_length=40,blank=True)
 color=models.CharField(max_length=40,blank=True)
 drivetrain=models.CharField(max_length=20,blank=True)
 seller=models.CharField(max_length=100,blank=True)
 location=models.CharField(max_length=100,blank=True)
 description=models.TextField(blank=True)
 def __str__(self): return f"{self.year} {self.make} {self.model}"
class Inquiry(models.Model):
 car=models.ForeignKey(Car,on_delete=models.PROTECT,related_name="inquiries")
 name=models.CharField(max_length=100)
 email=models.EmailField()
 message=models.TextField(max_length=2000)
 created_at=models.DateTimeField(auto_now_add=True)

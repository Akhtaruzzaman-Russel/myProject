from django.db import models

# Create your models here.

class ProductModel(models.Model):
    name=models.CharField(max_length=100, null=True)
    description=models.TextField(null=True)
    price=models.DecimalField(max_digits=10, decimal_places=2, null=True)
    created_at=models.DateField(auto_now_add=True, null=True)


class EventModel(models.Model):
    name=models.CharField(max_length=100, null=True)
    location=models.CharField(max_length=100, null=True)
    date=models.DateField(auto_now_add=True, null=True)
    description=models.TextField(null=True)



class ReviewModel(models.Model):
    title=models.CharField(max_length=100, null=True)
    content=models.TextField(null=True)
    rating=models.IntegerField(null=True)
    created_at=models.DateField(auto_now_add=True, null=True)





    

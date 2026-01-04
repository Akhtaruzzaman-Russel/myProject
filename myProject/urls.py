
from django.contrib import admin
from django.urls import path
from myProject.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('HomePage/', HomePage, name='HomePage'),
    path('ProductPage/', ProductPage, name='ProductPage'),
    path('EditProduct/<str:myid>', EditProduct, name='EditProduct'),
    path('DeleteProduct/<str:myid>', DeleteProduct, name='DeleteProduct'),
    path('UpdateProduct/', UpdateProduct, name='UpdateProduct'),
    path('EventPage/', EventPage, name='EventPage'),
    path('EditEvent/<str:myid>', EditEvent, name='EditEvent'),
    path('DeleteEvent/<str:myid>', DeleteEvent, name='DeleteEvent'),
    path('ReviewPage/', ReviewPage, name='ReviewPage'),
]

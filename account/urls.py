
from . import views
from django.urls import path,include


urlpatterns = [
    path('hh',views.registerpage),
]
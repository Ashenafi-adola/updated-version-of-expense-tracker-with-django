from django.urls import path
from .import views

urlpatterns = [
    path("view/", views.View, name="view"),
    path("", views.home, name= "home"),
    path("filter/", views.Filter, name="filter"),
    path("add/", views.Add, name="add"),
    
]
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.form_basics, name='form_basics'),
    path('client_form/', views.client_form, name='client_form'),
    path('showclientOrders/', views.showclientOrders, name='showclientOrders'),
    path('updateclientOrder/<int:id>/', views.updateclientOrder, name='updateclientOrder'),
    path('deleteclientOrder/<int:id>/', views.deleteclientOrder, name='deleteclientOrder'),
    path('addNewCityCountry/', views.addNewCityCountry, name='addNewCityCountry'),
]
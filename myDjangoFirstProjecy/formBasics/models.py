from django.db import models

# Create your models here.
class stores(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField(blank=True)

    def __str__(self):
        return self.name + " - " + self.address 

class vegetable(models.Model):
    name = models.CharField(max_length=100)
    taste = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    store = models.ForeignKey(stores, on_delete=models.CASCADE, null=True, blank=True)
    def __str__(self):
        return self.name + " - " + self.taste + " - " + str(self.price) + " - " + self.description

class cityCountry(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    def __str__(self):
        return self.name + " - " + self.country

class client(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    phone = models.CharField(max_length=100)
    address = models.TextField(blank=True)
    country = models.CharField(max_length=100, null=True, blank=True)
    city = models.CharField(max_length=100, null=True, blank=True)
    vegetable = models.ManyToManyField(vegetable, related_name='clients', blank=True)
    
    def __str__(self):
        # country_name = self.country.name if self.country else ""
        # city_name = self.city.name if self.city else ""
        # return f"{self.name} - {self.email} - {self.phone} - {self.address} - {country_name} - {city_name}"
        return self.name + " - " + self.email + " - " + self.phone + " - " + self.address
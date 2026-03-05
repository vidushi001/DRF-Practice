from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Grocery(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='grocery/',null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} - {self.price}'

class GroceryStore(models.Model):
    grocery = models.ManyToManyField(Grocery,related_name='grocery_stores')
    storeName = models.CharField(max_length=100)
    storeAddress = models.TextField(blank=True)

    def __str__(self):
        return f'{self.storeName} - {self.storeAddress}'

class Manufacturer(models.Model):
    grocery = models.OneToOneField(Grocery, on_delete=models.CASCADE,related_name='manufacturer')
    manufacturerName = models.CharField(max_length=100)
    manufacturerAddress = models.TextField(blank=True)
    def __str__(self):
        return f'{self.manufacturerName} - {self.manufacturerAddress}'

class GroceryUserReview(models.Model):
    grocery = models.ForeignKey(Grocery, on_delete=models.CASCADE,related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE,related_name='grocery_user_reviews')
    created_at = models.DateTimeField(auto_now_add=True)
    review = models.IntegerField(choices=[(1,'1 Star'),(2,'2 Stars'),(3,'3 Stars'),(4,'4 Stars'),(5,'5 Stars')], default=1)
    review_text = models.TextField(blank=True)
    def __str__(self):
        return f'{self.grocery.name} - {self.user.username} - {self.review} - {self.review_text}'


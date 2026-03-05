from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Fruit(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=100)
    taste = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='fruits/',null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name + " - " + self.color + " - " + self.taste + " - " + str(self.price) + " - " + self.description + " - " + str(self.image) + " - " + str(self.created_at) + " - " + str(self.updated_at)

#ForeignKey to User model ex-for one to many relationship
class UserReview(models.Model):
    reviewStart=[(1,'1 Star'),(2,'2 Stars'),(3,'3 Stars'),(4,'4 Stars'),(5,'5 Stars')]
    fruit = models.ForeignKey(Fruit, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    review = models.IntegerField(choices=reviewStart, default=1)
    review_text = models.TextField(blank=True)

    def __str__(self):
        return f'{self.fruit.name} - {self.user.username} - {self.review} - {self.review_text}'
        
#mamy to many relationship between Fruit and fruit store
class FruitStore(models.Model):
    fruit = models.ManyToManyField(Fruit,related_name='fruit_stores')
    storeName = models.CharField(max_length=100)
    storeAddress = models.TextField(blank=True)

    def __str__(self):
        return f'{self.storeName} - {self.storeAddress}'

#one to one relationship between Fruit and certificate
class FruitCertificate(models.Model):
    fruit = models.OneToOneField(Fruit, on_delete=models.CASCADE,related_name='certificate')
    certificateNumber = models.CharField(max_length=100)
    certificateDate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.fruit.name} - {self.certificateNumber} - {self.certificateDate}'
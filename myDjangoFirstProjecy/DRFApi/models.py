from django.db import models

# Create your models here.
class city(models.Model):
    city=models.CharField(max_length=100) 

class design(models.TextChoices):
    TL = 'T', 'Team load'
    QA = 'Q', 'QA'
    BA = 'B', 'BA'
    DL = 'D','Developer'

class BGroup(models.IntegerChoices):
    A = 1, 'A+'
    B = 2, 'B+'
    AB = 3, 'AB+'    

class empmodel(models.Model):
    empId= models.IntegerField()
    empName = models.CharField(max_length=100,blank=True)
    designation = models.CharField(max_length=1,choices=design.choices,default=design.DL)
    workingEXP= models.IntegerField()
    bloodGroup = models.IntegerField(choices=BGroup.choices,default=BGroup.AB)
    city = models.ForeignKey(city,null=True, blank=True,on_delete=models.CASCADE,related_name='emp')

   

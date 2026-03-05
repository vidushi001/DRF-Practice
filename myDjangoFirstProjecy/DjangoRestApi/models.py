from django.db import models

# Create your models here.
class classRoom(models.Model):
    room_number = models.CharField(max_length=100)
    room_name = models.CharField(max_length=100,null=True, blank=True)

    def __str__(self):
        return self.room_number + " - " + self.room_name

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    class_std = models.IntegerField()
    class_room = models.ForeignKey(classRoom,null=True, blank=True, on_delete=models.CASCADE,related_name='students')

    # def __str__(self):
    #     return self.name + " - " + str(self.age) + " - " + str(self.class_std)



from django.contrib import admin
from .models import Student, classRoom
# Register your models here.

class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'class_std')
admin.site.register(Student, StudentAdmin)
admin.site.register(classRoom)
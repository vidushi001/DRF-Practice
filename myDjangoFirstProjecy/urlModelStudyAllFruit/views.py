from django.shortcuts import render
from .models import Fruit
# Create your views here.
def all_fruit_config(request):
    fruits = Fruit.objects.all()
    return render(request, 'urlModelStudyAllFruit/allFruit.html', {'fruits': fruits})

def fruit_details(request, id):
    fruit = Fruit.objects.get(pk=id)
    if not fruit:
        return render(request, 'urlModelStudyAllFruit/fruit_not_found.html')
    return render(request, 'urlModelStudyAllFruit/fruit_Deatils.html', {'fruit': fruit})
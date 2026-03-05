from django.shortcuts import render
from .models import Grocery
# Create your views here.
def all_grocery_config(request):
    groceries = Grocery.objects.all()
    return render(request, 'urlModelStudyGrocery/allGrocery.html', {'groceries': groceries})

def grocery_details(request, id):
    grocery = Grocery.objects.get(pk=id)
    print(grocery.name)
    print(grocery.description)
    print(grocery.price)
    print(grocery.image)
    print(grocery.created_at)
    if not grocery:
        return render(request, 'urlModelStudyGrocery/grocery_not_found.html')
    return render(request, 'urlModelStudyGrocery/grocery_details.html', {'grocery': grocery})
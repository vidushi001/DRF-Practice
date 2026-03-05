from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    # return HttpResponse("Hello, world. This is home page.")
    return render(request, 'templateFiles/index.html')

def about(request):
    return render(request, 'templateFiles/about.html')

def contact(request):
    return render(request, 'templateFiles/contact.html')
 
def fruits(request):
    return render(request, 'templateFiles/index.html')


from django.shortcuts import render

# Create your views here.
def view_apple_config(request):
    return render(request, 'appleApp/apple-config.html')

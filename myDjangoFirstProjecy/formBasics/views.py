from django.shortcuts import render
from django.http import HttpResponse
from .form import vegetableForm, clientForm
from .models import client, cityCountry
# Create your views here.
def form_basics(request):
    if request.method == 'POST':
        form = vegetableForm(request.POST)
        if form.is_valid():
            form.save()
            form = vegetableForm()
            success_message = "Vegetable saved successfully"
            return render(request, 'formBasics/saveBlank-Form.html', {'form': form,"success_message":success_message})
        else:
            return render(request, 'formBasics/saveBlank-Form.html', {'form': form,"error_message":error_message})
    else:

        form = vegetableForm()
        success_message = "add a new vegetable to the database"
        return render(request, 'formBasics/saveBlank-Form.html', {'form': form,"success_message":success_message})

def client_form(request):
    if request.method == 'POST':
        form = clientForm(request.POST)
       
        print("form.is_valid",form.is_valid())
        if form.is_valid():
            form.save()
            form = clientForm()
            success_message = "Client saved successfully"
            return render(request, 'formBasics/orderSaved.html', {'form': form,"success_message":success_message})
        else:
            print("form.errors",form.errors)
            error_message = "Client not saved"
            return render(request, 'formBasics/orderSaved.html', {'form': form,"error_message":error_message})
    else:
        form = clientForm()
        success_message = "add a new client to the database"
        return render(request, 'formBasics/client-Form.html', {'form': form,"success_message":success_message})

def showclientOrders(request):
    clients = client.objects.all()
    print("clients",clients)
    return render(request, 'formBasics/client-order-show.html', {'clients': clients})

def updateclientOrder(request, id):
    print("id",id)
    clientData = client.objects.get(id=id)
    print("clientData",clientData)
    if request.method == 'POST':
        form = clientForm(request.POST, instance=clientData)
        print("form",form)
       
        print("form.is_valid",form.is_valid())
        if form.is_valid():
            form.save()
            form = clientForm(instance=clientData)
            success_message = "Client updated successfully"
            return render(request, 'formBasics/orderSaved.html', {'form': form,"success_message":success_message})
        else:
            print("form.errors",form.errors)
            error_message = "Client not updated"
            return render(request, 'formBasics/orderSaved.html', {'form': form,"error_message":error_message})
    else:
        form = clientForm(instance=clientData)
        success_message = "update client order"
        return render(request, 'formBasics/client-Form.html', {'form': form,"success_message":success_message})

    
def deleteclientOrder(request, id):
    client.objects.filter(id=id).delete()
    success_message = "Client order deleted successfully"
    return render(request, 'formBasics/client-order-show.html', {'success_message': success_message})


def addNewCityCountry(request):
    cityCountry.objects.create(name="chinguhasd", country="India")
    success_message = "City and Country Addedd successfully"
    cityCountryData = cityCountry.objects.all()
    print("cityCountryData",cityCountryData)
    return render(request, 'formBasics/city-country-Data.html', {'success_message': success_message, 'cityCountryData': cityCountryData})

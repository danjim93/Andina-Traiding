from django.shortcuts import redirect, render, HttpResponse
import pip._vendor.requests
from django.http import JsonResponse
from atmanagement.models import Bolsa, Accion, Orden, Inversionista
from atmanagement.forms import BolsaForm, AccionForm, OrdenForm, InversionistaForm
import json
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from MySQLdb import IntegrityError

def getQuotePrice(request, quote):
    url = 'https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={}&apikey=GZ48LWH9CQEE6TIS'.format(quote)
    response = pip._vendor.requests.get(url)
    data = response.json()
    price = data.get("Global Quote", {}).get("05. price") 
    # objOrdenes = Orden.objects.all()
    # for orden in objOrdenes:
    #     if(orden.accion==quote):
    #         print(orden.accion)
    #         orden.precio = price
    #         orden.save()
    return JsonResponse(data)

# Create your views here.

def indexInvestor(request):
    user = request.user
    objInversionista = Inversionista.objects.get(username=user.username)
    if(objInversionista is None):
        redirect('register')
    else:
        objAcciones = Accion.objects.all()
        for objAccion in objAcciones:
            url = 'https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={}&apikey=LA7JVR1C909PIYTH'.format(objAccion.quote)
            response = pip._vendor.requests.get(url)
            data = response.json()
            price = data.get("Global Quote", {}).get("05. price")
            print('Price'+str(price))
            if (str(price)!='None'):
                objAccion.precio = price
                objAccion.save()
        return render(request, 'indexATinvestor.html', {'acciones':objAcciones})



def signupUsuario(request):
    if request.method == 'GET':
        return render(request, 'signup.html', {"form": UserCreationForm})
    else:

        if request.POST["password1"] == request.POST["password2"]:
            try:
                user = User.objects.create_user(
                    request.POST["username"], password=request.POST["password1"])
                user.save()
                login(request, user)
                return redirect('home')
            except IntegrityError:
                return render(request, 'signup.html', {"form": UserCreationForm, "error": "Username already exists."})

        return render(request, 'signup.html', {"form": UserCreationForm, "error": "Passwords did not match."})
    

def registerUsuario(request):
    form = InversionistaForm()  
    user = request.user
    form.username = user.username
    return render(request,'register.html',{'form':form})


def login(request):  
   
        return redirect('home')


def addInversionista(request):
     if request.method == "POST":  
        form = InversionistaForm(request.POST)  
        print('OK')
        print(form.errors.as_json)
        if form.is_valid():  
            try:  
                form.save()  
                return redirect(indexInvestor)  
            except:  
                #pass  
                return redirect(indexInvestor)
#def login(request):
    

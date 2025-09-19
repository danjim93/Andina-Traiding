from django.shortcuts import render, redirect
import pip._vendor.requests
from django.http import JsonResponse
from atmanagement.models import Bolsa, Accion, Orden, Inversionista
from atmanagement.forms import BolsaForm, AccionForm, OrdenForm
from django.contrib.auth import authenticate
from atinvestor.views import getQuotePrice
from datetime import datetime


def indexOrden(request):
    user = request.user
    objInversionista = Inversionista.objects.get(username=user.username) 
    if request.method == "POST":  
        #print(request.POST)
        form = OrdenForm(request.POST)  
        #print(form.errors.as_json)
        #print(form)
        if form.is_valid():  
            try:   
                # .idinversionista = objInversionista.idinversionista
                # formform.fecha = datetime.now()
                # form.operacion = "compra"     
                # form.accion = "EC"        
                # print(form) 
                form.save()
                return redirect(indexOrden)  
            except:  
                #pass 
                return redirect(indexOrden)  
        else:
            print(form.errors.as_json)
    else:  
        #print(objInversionista.idinversionista)
        objOrdenes = Orden.objects.filter(idinversionista=objInversionista.idinversionista)
        objOrdenes = objOrdenes.filter(activa='T')
        for orden in objOrdenes:
            objAccion = Accion.objects.get(quote=orden.accion)
            orden.g_y_p = (objAccion.precio - orden.precio) * orden.cantidad
            if orden.operacion == "venta":
                orden.g_y_p = orden.g_y_p*-1
        #print(objOrdenes)
        return render(request, 'indexUsuario.html', {'ordenes':objOrdenes})
    

def ordenSearch(request, idorden):
    objOrden = Orden.objects.get(idorden=idorden)
    objOrden.activa = 'F'
    objOrden.save()
    return render(request, 'searchOrden.html', {'orden': objOrden})

def ordenCompra(request, idaccion):
    objAccion = Accion.objects.get(idaccion=idaccion)
    user = request.user
    objInversionista = Inversionista.objects.get(username=user.username) 
    form = OrdenForm(initial={'operacion': 'compra', 'accion': objAccion.quote
                              , 'fecha': datetime.now(), 'idinversionista':objInversionista.idinversionista, 'precio':objAccion.precio,
                              'cantidad': 0})
    if form.is_valid():
        form.save()
        return redirect(ordenCompra)
    return render(request, 'ordenCompra.html',{'form':form, 'accion':objAccion})
    
    
def ordenVenta(request, idaccion):
    objAccion = Accion.objects.get(idaccion=idaccion)
    user = request.user
    objInversionista = Inversionista.objects.get(username=user.username) 
    form = OrdenForm(initial={'operacion': 'venta', 'accion': objAccion.quote
    , 'fecha': datetime.now(), 'idinversionista':objInversionista.idinversionista, 'precio':objAccion.precio,
    'cantidad': 0})
    if form.is_valid():
        form.save()
        return redirect(ordenCompra)
    return render(request, 'ordenCompra.html',{'form':form, 'accion':objAccion})
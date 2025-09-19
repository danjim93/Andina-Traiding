from django.shortcuts import render
from django.shortcuts import render, redirect
from atmanagement.models import Pais
from atmanagement.forms import PaisForm

# Create your views here.

def paisList(request):  
    if request.method == "POST":  
        form = PaisForm(request.POST)  
        if form.is_valid():  
            try:  
                form.save()  
                return redirect(paisList)  
            except:  
                pass  
    else:  
        objPaises = Pais.objects.all()
        return render(request, "index.html", {'paises':objPaises})


def paisAdd(request):
    form = PaisForm()  
    return render(request,'add.html',{'form':form})

def paisEdit(request, pais_id):
    objPais = Pais.objects.get(idpais=pais_id)
    return render(request, "edit.html", {'pais':objPais})

def paisUpdate(request, pais_id):  
    objPais = Pais.objects.get(idpais=pais_id)  
    form = PaisForm(request.POST, instance = objPais)  
    if form.is_valid():  
        form.save()  
        return redirect(paisList)  
    return render(request, 'edit.html', {'pais': objPais}) 

def paisDelete(request, pais_id):  
    objPais = Pais.objects.get(idpais=pais_id)  
    objPais.delete()  
    return redirect(paisList) 

def paisSearch(request, pais_id):
    objPais = Pais.objects.get(idpais=pais_id)
    return render(request, 'search.html', {'pais': objPais})
    
 
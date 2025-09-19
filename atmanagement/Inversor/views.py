from django.shortcuts import render
from django.shortcuts import render, redirect
from atmanagement.models import Inversionista, Ciudad, Pais
from atmanagement.forms import InversionistaForm

def inversorList(request):  
    if request.method == "POST":  
        form = InversionistaForm(request.POST)  
        if form.is_valid():  
            try:  
                form.save()  
                return redirect(inversorList)  
            except:  
                #pass  
                return redirect(inversorList)
    else:  
        objInversionistas = Inversionista.objects.all()
        return render(request, "indexInversor.html", {'inversionistas':objInversionistas})
    
def inversorAdd(request):
    form = InversionistaForm()  
    return render(request,'addInversor.html',{'form':form})

def inversorEdit(request, inversionista_id):
    objInversor = Inversionista.objects.get(idinversionista=inversionista_id)
    objCiudades = Ciudad.objects.all()
    objPaises = Pais.objects.all()
    return render(request, "editInversor.html", {'inversionista':objInversor, 'ciudades':objCiudades, 
                                               'paises':objPaises})

def inversorUpdate(request, inversionista_id):  
    objInversor = Inversionista.objects.get(idinversionista=inversionista_id)  
    form = InversionistaForm(request.POST, instance = objInversor)  
    if form.is_valid():
        form.save()  
        return redirect(inversorList)  
    else:
        print(form.errors.as_json)
    #print(request.POST)
    return render(request, 'editInversor.html', {'inversionista': objInversor})

def inversorDelete(request, inversionista_id):  
    objInversor = Inversionista.objects.get(idinversionista=inversionista_id)  
    objInversor.delete()  
    return redirect(inversorList) 

 
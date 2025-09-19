from django.shortcuts import render, HttpResponse
from django.shortcuts import render, redirect
from atmanagement.models import Comisionista, Ciudad, Pais
from atmanagement.forms import ComisionistaForm

def comisionistaList(request):  
    if request.method == "POST":  
        form = ComisionistaForm(request.POST)  
        if form.is_valid():  
            try:  
                form.save()  
                return redirect(comisionistaList)  
            except:  
                #pass  
                return redirect(comisionistaList)
    else:  
        objComisionistas = Comisionista.objects.all()
        return render(request, "indexComisionista.html", {'comisionistas':objComisionistas})
    
def comisionistaAdd(request):
    form = ComisionistaForm()  
    return render(request,'addComisionista.html',{'form':form})

def comisionistaEdit(request, comisionista_id):
    objComisionista = Comisionista.objects.get(idcomisionista=comisionista_id) 
    objCiudades = Ciudad.objects.all()
    objPaises = Pais.objects.all()
    return render(request, "editComisionista.html", {'comisionista':objComisionista, 'ciudades':objCiudades
                                                     , 'paises':objPaises})

def comisionistaUpdate(request, comisionista_id):  
    objComisionista = Comisionista.objects.get(idcomisionista=comisionista_id)  
    form = ComisionistaForm(request.POST, instance = objComisionista)  
    if form.is_valid():  
        form.save()  
        print('Hey paso')
        return redirect(comisionistaList) 
    print(form.errors.as_json)
    return render(request, 'editComisionista.html', {'comisionista': objComisionista})

def comisionistaDelete(request, comisionista_id):  
    objComisionista = Comisionista.objects.get(idcomisionista=comisionista_id)  
    objComisionista.delete()  
    return redirect(comisionistaList) 

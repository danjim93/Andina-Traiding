from django.shortcuts import render
from django.shortcuts import render, redirect
from atmanagement.models import Ciudad, Pais, Situacioneconomica
from atmanagement.forms import CiudadForm


def ciudadList(request):  
    if request.method == "POST":  
        form = CiudadForm(request.POST)  
        print(form.errors.as_json)
        if form.is_valid():  
            try:  
                form.save()  
                return redirect(ciudadList)  
            except:  
                #pass 
                return redirect(ciudadList)  
    else:  
        objCiudades = Ciudad.objects.all()
        return render(request, "indexCiudad.html", {'ciudades':objCiudades})

def ciudadAdd(request):
    form = CiudadForm()  
    objPaises = Pais.objects.all()
    objSituaciones = Situacioneconomica.objects.all()
    return render(request,'addCiudad.html',{'form':form, 'paises':objPaises,
                                            'situaciones':objSituaciones})

def ciudadEdit(request, ciudad_id):
    objCiudad = Ciudad.objects.get(idciudad=ciudad_id)
    objSituaciones = Situacioneconomica.objects.all()
    objPaises = Pais.objects.all()
    return render(request, "editCiudad.html", {'ciudad':objCiudad, 'situaciones':objSituaciones, 
                                               'paises':objPaises})

def ciudadUpdate(request, ciudad_id):  
    objCiudad = Ciudad.objects.get(idciudad=ciudad_id)  
    form = CiudadForm(request.POST, instance = objCiudad)  
    if form.is_valid():  
        form.save()  
        print(request.POST)
        return redirect(ciudadList)  
    #print(request.POST)
    return render(request, "editCiudad.html", {'ciudad': objCiudad})

def ciudadDelete(request, ciudad_id):  
    objCiudad = Ciudad.objects.get(idciudad=ciudad_id)  
    objCiudad.delete()  
    return redirect(ciudadList)  

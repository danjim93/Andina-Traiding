
from django.shortcuts import render
from django.shortcuts import render, redirect
from atmanagement.models import Empresa, Pais, Ciudad
from atmanagement.forms import EmpresaForm

def empresaList(request):  
    if request.method == "POST":  
        form = EmpresaForm(request.POST)  
        if form.is_valid():  
            try:  
                form.save()  
                return redirect(empresaList)  
            except:  
                pass  
    else:  
        objEmpresas = Empresa.objects.all()
        return render(request, "indexEmpresa.html", {'empresas':objEmpresas})
    
def empresaAdd(request):
    form = EmpresaForm()  
    return render(request,'addEmpresa.html',{'form':form})

def empresaEdit(request, empresa_id):
    objEmpresa = Empresa.objects.get(idempresa=empresa_id)
    objPaises = Pais.objects.all()
    objCiudades = Ciudad.objects.all()
    return render(request, "editEmpresa.html", {'empresa':objEmpresa, 'paises':objPaises
                                                , 'ciudades':objCiudades})

def empresaUpdate(request, empresa_id):  
    objEmpresa = Empresa.objects.get(idempresa=empresa_id)  
    form = EmpresaForm(request.POST, instance = objEmpresa)  
    if form.is_valid():  
        form.save()  
        print('Hey paso')
        return redirect(empresaList)  
    print(request.POST)
    return render(request, 'editEmpresa.html', {'empresa': objEmpresa})

def empresaDelete(request, empresa_id):  
    objEmpresa = Empresa.objects.get(idempresa=empresa_id)  
    objEmpresa.delete()  
    return redirect(empresaList) 
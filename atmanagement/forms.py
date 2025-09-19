from django import forms  
from .models import Pais
from .models import Ciudad
from .models import Inversionista
from .models import Empresa
from .models import Comisionista
from .models import Bolsa
from .models import Accion
from .models import Orden


class PaisForm(forms.ModelForm):  
    class Meta:  
        model = Pais  
        fields = "__all__"
        
class CiudadForm(forms.ModelForm):  
    class Meta:  
        model = Ciudad  
        fields = "__all__"     

class InversionistaForm(forms.ModelForm):  
    class Meta:  
        model = Inversionista  
        fields = "__all__"
        
class EmpresaForm(forms.ModelForm):  
    class Meta:  
        model = Empresa  
        fields = "__all__"
        
class ComisionistaForm(forms.ModelForm):
    class Meta:
        model = Comisionista
        fields = "__all__"
        
class BolsaForm(forms.ModelForm):
    class Meta:
        model = Bolsa
        fields = "__all__"
        
class AccionForm(forms.ModelForm):
    class Meta:
        model = Accion
        fields = "__all__"
        
class OrdenForm(forms.ModelForm):
    class Meta:
        model = Orden
        fields = "__all__"
from django.urls import path
from atinvestor.views import *
from atinvestor.Orden.views import *


urlpatterns=[
   path('getQuotePrice/<str:quote>', getQuotePrice),
   path('', indexInvestor),
   path('indexUsuario', indexOrden),
   path('indexATinvestor', indexInvestor),
   path('orden/search/<int:idorden>', ordenSearch),
   path('orden/compra/<int:idaccion>', ordenCompra),   
   path('orden/venta/<int:idaccion>', ordenVenta),
   path('signup', signupUsuario),
   path('register', registerUsuario),
   path('login', login),
   path('addInversionista', addInversionista)
]
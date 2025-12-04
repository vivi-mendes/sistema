
from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_gastos, name='lista_gastos'),
    path('novo/', views.adicionar_gasto, name='adicionar_gasto'),
    path('remover/<int:gasto_id>/', views.remover_gasto, name='remover_gasto'),
]

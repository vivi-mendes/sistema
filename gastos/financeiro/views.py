from django.shortcuts import render, redirect, get_object_or_404 
from .models import Gasto
from .forms import GastoForm

def lista_gastos(request):
    gastos = Gasto.objects.all().order_by('-data')
    total = sum(g.valor for g in gastos)
    return render(request, 'lista_gastos.html', {'gastos': gastos, 'total': total})

def adicionar_gasto(request):
    if request.method == 'POST':
        form = GastoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_gastos')
    else:
        form = GastoForm()
    return render(request, 'adicionar_gasto.html', {'form': form})

def remover_gasto(request, gasto_id):
    gasto = get_object_or_404(Gasto, id=gasto_id)
    
    if request.method == 'POST':
        gasto.delete()
        return redirect('lista_gastos')
    return redirect('lista_gastos')

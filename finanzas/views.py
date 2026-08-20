from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Movimiento, Categoria, Deuda

@login_required
def dashboard_view(request):
    movimientos = Movimiento.objects.all().order_by('-fecha')[:10]
    categorias = Categoria.objects.all()
    deudas = Deuda.objects.all()
    
    context = {
        'movimientos': movimientos,
        'categorias': categorias,
        'deudas': deudas,
    }
    return render(request, 'finanzas/dashboard.html', context)


@login_required
def crear_movimiento_rapido(request):
    if request.method == 'POST':
        monto = request.POST.get('monto')
        tipo = request.POST.get('tipo')
        categoria_id = request.POST.get('categoria')
        descripcion = request.POST.get('descripcion')
        
        if monto and categoria_id:
            categoria = Categoria.objects.get(id=categoria_id)
            Movimiento.objects.create(
                monto=monto,
                tipo=tipo,
                categoria=categoria,
                descripcion=descripcion
            )
    return redirect('dashboard')
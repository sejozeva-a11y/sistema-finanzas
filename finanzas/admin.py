from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Categoria, Deuda, MetaAhorro, Movimiento


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo')
    list_filter = ('tipo',)
    search_fields = ('nombre',)


@admin.register(Movimiento)
class MovimientoAdmin(admin.ModelAdmin):
    list_display = ('fecha', 'tipo_badge', 'monto_formateado', 'categoria', 'descripcion')
    list_filter = ('tipo', 'categoria', 'fecha')
    search_fields = ('descripcion', 'categoria__nombre')
    ordering = ('-fecha',)
    list_per_page = 20

    def tipo_badge(self, obj):
        if obj.tipo == 'INGRESO':
            return mark_safe('<span style="background-color: #28a745; color: white; padding: 4px 8px; border-radius: 4px; font-weight: bold;">Ingreso</span>')
        return mark_safe('<span style="background-color: #dc3545; color: white; padding: 4px 8px; border-radius: 4px; font-weight: bold;">Gasto</span>')
    tipo_badge.short_description = 'Tipo'

    def monto_formateado(self, obj):
        return f"L. {obj.monto:,.2f}"
    monto_formateado.short_description = 'Monto'


@admin.register(Deuda)
class DeudaAdmin(admin.ModelAdmin):
    list_display = ('acreedor', 'monto_total_formateado', 'saldo_pendiente_formateado', 'fecha_limite_pago', 'estado_pago')
    list_filter = ('fecha_limite_pago',)
    search_fields = ('acreedor', 'descripcion')
    ordering = ('fecha_limite_pago',)

    def monto_total_formateado(self, obj):
        return f"L. {obj.monto_total:,.2f}"
    monto_total_formateado.short_description = 'Monto Total'

    def saldo_pendiente_formateado(self, obj):
        return f"L. {obj.saldo_pendiente:,.2f}"
    saldo_pendiente_formateado.short_description = 'Saldo Pendiente'

    def estado_pago(self, obj):
        if obj.saldo_pendiente <= 0:
            return mark_safe('<span style="color: #28a745; font-weight: bold;">✔ Pagada</span>')
        return mark_safe('<span style="color: #dc3545; font-weight: bold;">⏳ Pendiente</span>')
    estado_pago.short_description = 'Estado'


@admin.register(MetaAhorro)
class MetaAhorroAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'monto_objetivo_formateado', 'monto_actual_formateado', 'barra_progreso', 'fecha_limite')
    search_fields = ('nombre',)

    def monto_objetivo_formateado(self, obj):
        return f"L. {obj.monto_objetivo:,.2f}"
    monto_objetivo_formateado.short_description = 'Objetivo'

    def monto_actual_formateado(self, obj):
        return f"L. {obj.monto_actual:,.2f}"
    monto_actual_formateado.short_description = 'Ahorrado'

    def barra_progreso(self, obj):
        porcentaje = obj.porcentaje_progreso() if callable(getattr(obj, 'porcentaje_progreso', None)) else (
            min(int((obj.monto_actual / obj.monto_objetivo) * 100), 100) if obj.monto_objetivo > 0 else 0
        )
        html = f'''
        <div style="width: 100px; background-color: #e9ecef; border-radius: 4px; overflow: hidden; display: inline-block;">
            <div style="width: {porcentaje}%; background-color: #17a2b8; height: 16px; text-align: center; color: white; font-size: 10px; line-height: 16px;">
                {porcentaje}%
            </div>
        </div>
        '''
        return mark_safe(html)
    barra_progreso.short_description = 'Progreso'
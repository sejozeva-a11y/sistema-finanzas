from django.db import models

class Categoria(models.Model):
    TIPO_CHOICES = [
        ('INGRESO', 'Ingreso / Entrada'),
        ('GASTO', 'Gasto / Salida'),
    ]
    nombre = models.CharField(max_length=100, verbose_name="Nombre de la Categoría")
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES, default='GASTO', verbose_name="Tipo de Categoría")

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"

    def __str__(self):
        return f"{self.nombre} ({self.get_tipo_display()})"

class Movimiento(models.Model):
    TIPO_CHOICES = [
        ('INGRESO', 'Ingreso / Entrada'),
        ('GASTO', 'Gasto / Salida'),
    ]
    
    descripcion = models.CharField(max_length=200, verbose_name="Descripción / Concepto")
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES, default='GASTO', verbose_name="Tipo")
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Categoría")
    monto = models.DecimalField(max_digits=14, decimal_places=2, verbose_name="Monto (L.)")
    fecha = models.DateField(verbose_name="Fecha")
    comprobante = models.FileField(upload_to='comprobantes/', blank=True, null=True, verbose_name="Foto / PDF del Comprobante")
    notas = models.TextField(blank=True, null=True, verbose_name="Notas adicionales")
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Movimiento Financiero"
        verbose_name_plural = "Movimientos (Ingresos y Gastos)"

    def __str__(self):
        return f"{self.get_tipo_display()} - {self.descripcion}: L. {self.monto:,.2f}"

class Deuda(models.Model):
    acreedor = models.CharField(max_length=100, verbose_name="¿A quién le debes / Quién te debe?")
    monto_total = models.DecimalField(max_digits=14, decimal_places=2, verbose_name="Monto inicial (L.)")
    saldo_pendiente = models.DecimalField(max_digits=14, decimal_places=2, verbose_name="Saldo actual pendiente (L.)")
    fecha_limite_pago = models.DateField(verbose_name="Fecha límite de pago")
    completada = models.BooleanField(default=False, verbose_name="¿Pagada en su totalidad?")
    notas = models.TextField(blank=True, null=True, verbose_name="Notas adicionales")

    class Meta:
        verbose_name = "Deuda / Cuentas por Pagar"
        verbose_name_plural = "Deudas y Cuentas por Pagar"

    def __str__(self):
        return f"Deuda con {self.acreedor} - Saldo: L. {self.saldo_pendiente:,.2f}"

class MetaAhorro(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre de la Meta")
    monto_objetivo = models.DecimalField(max_digits=14, decimal_places=2, verbose_name="Monto Objetivo (L.)")
    monto_actual = models.DecimalField(max_digits=14, decimal_places=2, default=0.00, verbose_name="Monto Ahorrado Actual (L.)")
    fecha_limite = models.DateField(blank=True, null=True, verbose_name="Fecha Límite")

    @property
    def porcentaje_progreso(self):
        if self.monto_objetivo > 0:
            progreso = (self.monto_actual / self.monto_objetivo) * 100
            return min(int(progreso), 100)
        return 0

    class Meta:
        verbose_name = "Meta de Ahorro"
        verbose_name_plural = "Metas de Ahorro"

    def __str__(self):
        return f"{self.nombre} - L. {self.monto_actual:,.2f} de L. {self.monto_objetivo:,.2f}"
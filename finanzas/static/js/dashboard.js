document.addEventListener('DOMContentLoaded', function () {
    const ingresosElem = document.getElementById('ingresos-data');
    const gastosElem = document.getElementById('gastos-data');
    const deudasElem = document.getElementById('deudas-data');

    if (ingresosElem && gastosElem && deudasElem) {
        const ingresos = JSON.parse(ingresosElem.textContent);
        const gastos = JSON.parse(gastosElem.textContent);
        const deudas = JSON.parse(deudasElem.textContent);

        const ctx = document.getElementById('balanceChart').getContext('2d');
        new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Ingresos', 'Gastos', 'Deudas Pendientes'],
                datasets: [{
                    data: [ingresos, gastos, deudas],
                    backgroundColor: ['#198754', '#0d6efd', '#dc3545']
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { position: 'bottom' }
                }
            }
        });
    }
});
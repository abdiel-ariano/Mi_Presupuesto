# Mi Presupuesto

Aplicación de finanzas personales para llevar el control de ingresos y gastos.

## Características

- Agrega ingresos y gastos
- Calcula tu balance automáticamente
- Guarda todo en archivo (no se pierde al cerrar)
- Validaciones para no meter datos malos
- Diseño con colores: verde para ingresos, rojo para gastos

## Cómo usar

1. Instala Flet:
   pip install flet

2. Corre la app:
   python interfaz.py

3. Empieza a registrar tus movimientos

## Archivos

- transaccion.py: Define qué es un movimiento financiero
- validador.py: Revisa que los datos sean correctos
- finanzas.py: Maneja la lógica y guarda en archivo
- interfaz.py: La pantalla bonita con Flet

## Datos guardados

Todo se guarda en el archivo `mis_datos.txt` en formato JSON.
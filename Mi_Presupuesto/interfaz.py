# Todo lo visual, ahora con más colores y mejor diseño

import flet as ft
from finanzas import Finanzas
from validador import Validador

def main(pagina):
    mis_finanzas = Finanzas()
    validador = Validador()
    
    # Colores bonitos
    COLOR_INGRESO = "green"
    COLOR_GASTO = "red"
    COLOR_FONDO = "lightblue"
    
    titulo = ft.Text("Mi Presupuesto", size=35, color="darkblue", weight="bold")
    
    # Campos de entrada
    campo_concepto = ft.TextField(
        label="Concepto (ej: Comida, Sueldo)",
        width=300,
        hint_text="Escribe aquí..."
    )
    
    campo_monto = ft.TextField(
        label="Monto en pesos",
        width=150,
        hint_text="0.00"
    )
    
    # Selector de tipo
    selector_tipo = ft.Dropdown(
        label="Tipo",
        width=150,
        options=[
            ft.dropdown.Option("ingreso", "Ingreso 💰"),
            ft.dropdown.Option("gasto", "Gasto 💸")
        ],
        value="gasto"
    )
    
    mensaje = ft.Text(size=16)
    lista_movimientos = ft.Column(scroll="auto", height=300)
    
    # Mostrar el balance grande
    texto_balance = ft.Text(size=25, weight="bold")
    
    def actualizar_pantalla():
        lista_movimientos.controls.clear()
        
        movimientos = mis_finanzas.obtener_todos()
        
        if len(movimientos) == 0:
            lista_movimientos.controls.append(
                ft.Text("No hay movimientos aún", italic=True, color="gray")
            )
        else:
            for movimiento in movimientos:
                color = COLOR_INGRESO if movimiento.es_ingreso() else COLOR_GASTO
                icono = "⬆️" if movimiento.es_ingreso() else "⬇️"
                
                fila = ft.Container(
                    content=ft.Row([
                        ft.Text(f"{icono} {movimiento.concepto}", width=200),
                        ft.Text(f"${movimiento.monto}", color=color, weight="bold")
                    ]),
                    bgcolor="white",
                    padding=10,
                    border_radius=5,
                    margin=5
                )
                lista_movimientos.controls.append(fila)
        
        balance = mis_finanzas.calcular_balance()
        texto_balance.value = f"Balance: ${balance}"
        
        if balance > 0:
            texto_balance.color = COLOR_INGRESO
        elif balance < 0:
            texto_balance.color = COLOR_GASTO
        else:
            texto_balance.color = "black"
        
        pagina.update()
    
    def boton_agregar_click(e):
        concepto = campo_concepto.value
        monto_texto = campo_monto.value
        tipo = selector_tipo.value
        
        # Validamos todo primero
        ok_concepto, msg_concepto = validador.validar_concepto(concepto)
        if not ok_concepto:
            mensaje.value = msg_concepto
            mensaje.color = "red"
            pagina.update()
            return
        
        ok_monto, msg_monto, monto_numero = validador.validar_monto(monto_texto)
        if not ok_monto:
            mensaje.value = msg_monto
            mensaje.color = "red"
            pagina.update()
            return
        
        ok_tipo, msg_tipo = validador.validar_tipo(tipo)
        if not ok_tipo:
            mensaje.value = msg_tipo
            mensaje.color = "red"
            pagina.update()
            return
        
        # Si todo está bien, guardamos
        exito, msg = mis_finanzas.agregar(concepto, monto_numero, tipo)
        
        if exito:
            mensaje.value = "¡Guardado correctamente!"
            mensaje.color = COLOR_INGRESO
            campo_concepto.value = ""
            campo_monto.value = ""
            actualizar_pantalla()
        else:
            mensaje.value = msg
            mensaje.color = "red"
        
        pagina.update()
    
    boton_agregar = ft.ElevatedButton(
        "Agregar Movimiento",
        on_click=boton_agregar_click,
        bgcolor="blue",
        color="white",
        width=200
    )
    
    # Armamos la pantalla
    pagina.bgcolor = COLOR_FONDO
    pagina.padding = 20
    
    pagina.add(titulo)
    pagina.add(ft.Divider())
    
    # Formulario
    fila_formulario = ft.Row([
        campo_concepto,
        campo_monto,
        selector_tipo,
        boton_agregar
    ], wrap=True)
    
    pagina.add(fila_formulario)
    pagina.add(mensaje)
    pagina.add(ft.Divider())
    pagina.add(texto_balance)
    pagina.add(ft.Text("Historial de movimientos:", weight="bold"))
    pagina.add(lista_movimientos)
    
    # Cargamos datos existentes al iniciar
    actualizar_pantalla()

ft.app(target=main)
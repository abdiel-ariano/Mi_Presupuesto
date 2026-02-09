# Maneja todas las cuentas y guarda en archivo

import json
from transaccion import Transaccion

class Finanzas:
    def __init__(self):
        self.transacciones = []
        self.archivo = "mis_datos.txt"
        self.cargar_datos()
    
    def agregar(self, concepto, monto, tipo):
        nueva = Transaccion(concepto, monto, tipo)
        self.transacciones.append(nueva)
        self.guardar_datos()
        return True, "Transacción guardada"
    
    def calcular_balance(self):
        total = 0
        for t in self.transacciones:
            if t.es_ingreso():
                total = total + t.monto
            else:
                total = total - t.monto
        return total
    
    def obtener_todos(self):
        return self.transacciones
    
    def guardar_datos(self):
        # Convertimos objetos a diccionarios para guardar
        lista_para_guardar = []
        for t in self.transacciones:
            diccionario = {
                "concepto": t.concepto,
                "monto": t.monto,
                "tipo": t.tipo
            }
            lista_para_guardar.append(diccionario)
        
        # Guardamos en archivo de texto
        with open(self.archivo, "w") as f:
            json.dump(lista_para_guardar, f)
    
    def cargar_datos(self):
        try:
            with open(self.archivo, "r") as f:
                lista_cargada = json.load(f)
            
            # Convertimos diccionarios de vuelta a objetos
            for d in lista_cargada:
                transaccion = Transaccion(d["concepto"], d["monto"], d["tipo"])
                self.transacciones.append(transaccion)
        except FileNotFoundError:
            # Si no existe el archivo, empezamos vacíos
            pass
# Se encarga de revisar que los datos sean correctos
# Antes de guardar nada, pasamos por aquí

class Validador:
    def validar_concepto(self, texto):
        if not texto or len(texto.strip()) == 0:
            return False, "El concepto no puede estar vacío"
        if len(texto) > 50:
            return False, "El concepto es muy largo (máximo 50 letras)"
        return True, "OK"
    
    def validar_monto(self, numero_texto):
        try:
            numero = float(numero_texto)
            if numero <= 0:
                return False, "El monto debe ser mayor a cero", 0
            if numero > 1000000:
                return False, "El monto es muy grande", 0
            return True, "OK", numero
        except ValueError:
            return False, "Eso no es un número válido", 0
    
    def validar_tipo(self, tipo):
        if tipo not in ["ingreso", "gasto"]:
            return False, "El tipo debe ser ingreso o gasto"
        return True, "OK"
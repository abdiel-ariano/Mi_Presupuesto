# Guarda la información de un gasto o ingreso

class Transaccion:
    def __init__(self, concepto, monto, tipo):
        self.concepto = concepto
        self.monto = monto
        self.tipo = tipo  # puede ser "ingreso" o "gasto"
    
    def es_gasto(self):
        return self.tipo == "gasto"
    
    def es_ingreso(self):
        return self.tipo == "ingreso"
    
    def __str__(self):
        signo = "+" if self.es_ingreso() else "-"
        return f"{signo} ${self.monto} - {self.concepto}"
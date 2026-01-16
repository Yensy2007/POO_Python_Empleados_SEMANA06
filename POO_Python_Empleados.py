"""
Programa que aplica los conceptos de Programación Orientada a Objetos en Python:
- Clase y Objeto
- Herencia
- Encapsulación
- Polimorfismo
"""

# Clase base Empleado
class Empleado:
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self._salario = salario  # atributo encapsulado

    def mostrar_info(self):
        return f"Empleado: {self.nombre}"

    def calcular_salario(self):
        return self._salario


# Clase derivada EmpleadoTiempoCompleto
class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, nombre, salario, bono):
        super().__init__(nombre, salario)
        self.bono = bono

    # Polimorfismo: sobrescritura del método
    def calcular_salario(self):
        return self._salario + self.bono


# Entrada de datos por el usuario
nombre = input("Ingrese el nombre del empleado: ")
salario = float(input("Ingrese el salario base: "))

tipo = input("¿Es empleado a tiempo completo? (si/no): ")

if tipo.lower() == "si":
    bono = float(input("Ingrese el bono: "))
    empleado = EmpleadoTiempoCompleto(nombre, salario, bono)
else:
    empleado = Empleado(nombre, salario)

print("\n--- Información del empleado ---")
print(empleado.mostrar_info())
print("Salario:", empleado.calcular_salario())


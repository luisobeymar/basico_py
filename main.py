from persona import Persona
from app import App
App().clear()

Persona1 = Persona("123456789", "Juan Perez", "Masculino", 30, "555-1234")
Persona1.imprimir_datos()
persona2 = Persona("987654321", "Maria Lopez", "Femenino", 25, "555-5678")
persona2.imprimir_datos()   
persona3 = Persona("456789123", "Carlos Sanchez", "Masculino", 40, "555-9012")
persona3.imprimir_datos()

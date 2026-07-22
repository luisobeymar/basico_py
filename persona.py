class Persona:
    def __init__(self, cedula, nombre, sexo, edad, telefono, correo):
        self.cedula = cedula
        self.nombre = nombre
        self.sexo = sexo
        self.edad = edad
        self.telefono = telefono
        self.correo = correo

    def imprimir_datos(self):
        print(f"Cedula: {self.cedula}")
        print(f"Nombre: {self.nombre}")
        print(f"Sexo: {self.sexo}")
        print(f"Edad: {self.edad}")
        print(f"Telefono: {self.telefono}")
        print(f"Correo: {self.correo}")
    def ver_Anios(self):
        print(f"Tengo {self.edad} años  ")
        
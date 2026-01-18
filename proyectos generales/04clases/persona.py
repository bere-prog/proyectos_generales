class Persona:
    def __init__(self,nombre,edad):
        self.nombre=nombre,
        self.edad=edad  

    def saludar1(self):
        return("hola mi nombre es  ",self.nombre,"y mi edad es  ",self.edad)

    def saludar2(self):
        return(f"hola mi nombre es: {self.nombre} y mi edad es {self.edad}")
        
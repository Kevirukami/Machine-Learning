class pajaro: #primera clase
    def __init__(self, especie, nacionalidad, color):
        self.especie = especie # atributo 1 definir especie
        self.nacionalidad = nacionalidad #atributo 2 definir de donde es
        self.color = color #atributo 3 definir color

class perro: #segunda clase
    def __init__(self, nombre, raza, edad):
        self.nombre = nombre #atributo 1 definir nombre
        self.raza = raza #atributo 2 definir raza
        self.edad = edad #atributo 3 definir edad

mi_paloma = pajaro("Paloma", "Peruana", "Gris") #caracteristicas de la clase pajaro

mi_perro = perro("Fede", "Pomeranian", "11 meses") #caracteristicas de la clase perro

print(f"Pajaro: Es una {mi_paloma.especie} {mi_paloma.nacionalidad} de color {mi_paloma.color}") #imprime las caracteristicas de la paloma
print(f"Guau Guau: Se llama {mi_perro.nombre}, es un {mi_perro.raza} y tiene {mi_perro.edad}") #imprime las caracteristicas del perro
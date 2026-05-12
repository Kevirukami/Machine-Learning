class pajaro:
    def __init__(self, especie, nacionalidad, color):
        self.especie = especie
        self.nacionalidad = nacionalidad
        self.color = color

class perro:
    def __init__(self, nombre, raza, edad):
        self.nombre = nombre
        self.raza = raza
        self.edad = edad

mi_paloma = pajaro("Paloma", "Peruana", "Gris")

mi_perro = perro("Fede", "Pomeranian", "11 meses")

print(f"Pajaro: Es una {mi_paloma.especie} {mi_paloma.nacionalidad} de color {mi_paloma.color}")
print(f"Guau Guau: Se llama {mi_perro.nombre}, es un {mi_perro.raza} y tiene {mi_perro.edad}")
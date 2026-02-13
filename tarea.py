# Clase base
class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

    def get_nombre(self):
        return self.nombre


# Subclase Alumno
class Alumno(Persona):
    def __init__(self, nombre, carnet, promedio):
        super().__init__(nombre)
        self.carnet = carnet
        self.promedio = promedio

    def get_carnet(self):
        return self.carnet

    def __str__(self):
        return f"{self.nombre} | Carnet: {self.carnet} | Promedio: {self.promedio}"


# Subclase Instructor
class Instructor(Persona):
    def __init__(self, nombre, especialidad):
        super().__init__(nombre)
        self.especialidad = especialidad


# Clase que maneja los alumnos
class Academia:
    def __init__(self):
        self.alumnos = []

    def inscribir(self):
        nombre = input("Nombre del alumno: ")
        carnet = input("Carnet: ")

        # Revisar que no se repita el carnet
        for alumno in self.alumnos:
            if alumno.get_carnet() == carnet:
                print("Ese carnet ya está usado ")
                return

        promedio = float(input("Promedio: "))
        self.alumnos.append(Alumno(nombre, carnet, promedio))
        print("Alumno agregado ")

    def listar(self):
        if not self.alumnos:
            print("Aún no hay alumnos ")
            return

        print("\nAlumnos inscritos:")
        for alumno in self.alumnos:
            print(alumno)

    def buscar(self):
        carnet = input("Carnet a buscar: ")
        for alumno in self.alumnos:
            if alumno.get_carnet() == carnet:
                print("Lo encontré ")
                print(alumno)
                return
        print("No existe ese alumno ")


# Clase principal
class Main:
    def __init__(self):
        self.academia = Academia()

    def ejecutar(self):
        while True:
            print("""
----- MENÚ -----
1. Agregar alumno
2. Ver alumnos
3. Buscar alumno
4. Salir
""")
            opcion = input("Elige una opción: ")

            match opcion:
                case "1":
                    self.academia.inscribir()
                case "2":
                    self.academia.listar()
                case "3":
                    self.academia.buscar()
                case "4":
                    print("Listo, cerrando programa ")
                    break
                case _:
                    print("Opción no válida ")


# Ejecutar programa
if __name__ == "__main__":
    Main().ejecutar()

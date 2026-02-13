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
        return f"Nombre: {self.nombre} | Carnet: {self.carnet} | Promedio: {self.promedio}"


# Subclase Instructor
class Instructor(Persona):
    def __init__(self, nombre, especialidad):
        super().__init__(nombre)
        self.especialidad = especialidad


# Clase que gestiona los alumnos
class Academia:
    def __init__(self):
        self.alumnos = []

    def inscribir(self):
        nombre = input("Nombre del alumno: ")
        carnet = input("Carnet: ")

        # Verifica que el carnet no se repita
        for alumno in self.alumnos:
            if alumno.get_carnet() == carnet:
                print("❌ El carnet ya existe.")
                return

        promedio = float(input("Promedio: "))
        nuevo_alumno = Alumno(nombre, carnet, promedio)
        self.alumnos.append(nuevo_alumno)
        print("✅ Alumno inscrito correctamente.")

    def listar(self):
        if not self.alumnos:
            print("No hay alumnos inscritos.")
            return

        print("\n📋 LISTA DE ALUMNOS")
        for alumno in self.alumnos:
            print(alumno)

    def buscar(self):
        carnet = input("Ingrese el carnet a buscar: ")
        for alumno in self.alumnos:
            if alumno.get_carnet() == carnet:
                print("🔎 Alumno encontrado:")
                print(alumno)
                return
        print("❌ Alumno no encontrado.")


# Clase principal
class Main:
    def __init__(self):
        self.academia = Academia()

    def ejecutar(self):
        while True:
            print("""
===== MENÚ =====
1. Inscribir alumno
2. Listar alumnos
3. Buscar alumno por carnet
4. Salir
""")
            opcion = input("Seleccione una opción: ")

            match opcion:
                case "1":
                    self.academia.inscribir()
                case "2":
                    self.academia.listar()
                case "3":
                    self.academia.buscar()
                case "4":
                    print("👋 Saliendo del sistema...")
                    break
                case _:
                    print("⚠ Opción inválida.")


# Ejecutar el programa
if __name__ == "__main__":
    app = Main()
    app.ejecutar()

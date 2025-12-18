
import math
import json
import time
import random
import threading

# EJERCICIO 3

class Figura:
    def area(self):
        pass
    def perimetro(self):
        pass

class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def area(self):
        return self.base * self.altura
    def perimetro(self):
        return 2 * (self.base + self.altura)

class Triangulo(Figura):
    def __init__(self, base, altura, lado1, lado2):
        self.base = base
        self.altura = altura
        self.lado1 = lado1
        self.lado2 = lado2
    def area(self):
        return (self.base * self.altura) / 2
    def perimetro(self):
        return self.base + self.lado1 + self.lado2

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio
    def area(self):
        return math.pi * self.radio ** 2
    def perimetro(self):
        return 2 * math.pi * self.radio


# EJERCICIO 4

class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.disponible = True
    def prestar(self):
        if self.disponible:
            self.disponible = False
            print("Libro prestado")
        else:
            print("Libro no disponible")
    def devolver(self):
        self.disponible = True

class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato, tamanioMB):
        super().__init__(titulo, autor, anio)
        self.formato = formato
        self.tamanioMB = tamanioMB
    def prestar(self):
        print("Libro digital siempre disponible")

class Biblioteca:
    def __init__(self):
        self.libros = []
    def agregar_libro(self, libro):
        self.libros.append(libro)
    def listar_libros(self):
        for l in self.libros:
            estado = "Disponible" if l.disponible else "Prestado"
            print(f"{l.titulo} - {l.autor} - {estado}")
    def buscar_por_autor(self, autor):
        encontrados = False
        for l in self.libros:
            if l.autor.lower() == autor.lower():
                print(l.titulo)
                encontrados = True
        if not encontrados:
            print("No se encontraron libros")
    def prestar_libro(self, titulo):
        for l in self.libros:
            if l.titulo.lower() == titulo.lower():
                l.prestar()
                return
        print("Libro no encontrado")

biblioteca = Biblioteca()


# EJERCICIO 5

class OperadorInvalido(Exception):
    pass
def calcular(expresion):
    try:
        n1, op, n2 = expresion.split()
        n1 = float(n1)
        n2 = float(n2)
        if op == "+":
            return n1 + n2
        elif op == "-":
            return n1 - n2
        elif op == "*":
            return n1 * n2
        elif op == "/":
            if n2 == 0:
                raise ZeroDivisionError
            return n1 / n2
        else:
            raise OperadorInvalido()
    except ZeroDivisionError:
        return "Error: división entre cero"
    except ValueError:
        return "Error: valores inválidos"
    except OperadorInvalido:
        return "Error: operador inválido"


# EJERCICIO 7

def copiar_texto(origen, destino):
    with open(origen, "r") as o, open(destino, "w") as d:
        d.write(o.read())
def copiar_binario(origen, destino):
    with open(origen, "rb") as o, open(destino, "wb") as d:
        d.write(o.read())


# EJERCICIO 8

def equipos_a_json():
    equipos = []
    cantidad = int(input("Cantidad de equipos: "))
    for _ in range(cantidad):
        nombre = input("Nombre: ")
        pais = input("País: ")
        ataque = int(input("Nivel de ataque: "))
        defensa = int(input("Nivel de defensa: "))
        equipos.append({
            "Nombre": nombre,
            "País": pais,
            "nivelAtaque": ataque,
            "nivelDefensa": defensa
        })
    print(json.dumps(equipos, indent=4, ensure_ascii=False))


# EJERCICIO 9

def consulta_bd():
    tiempo = random.randint(1, 5)
    time.sleep(tiempo)
    print(f"Consulta terminada en {tiempo}s")
def ejecutar_hilos():
    hilos = []
    for _ in range(3):
        hilo = threading.Thread(target=consulta_bd)
        hilos.append(hilo)
        hilo.start()
    for h in hilos:
        h.join()


# Menú de ejecución 

def menu():
    while True:
        print("""
LABORATORIO 21
1. Figuras geométricas
2. Biblioteca
3. Calculadora
4. Copiar archivo
5. Equipos a JSON
6. Simular consultas (hilos)
0. Salir
""")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            r = Rectangulo(4, 5)
            t = Triangulo(3, 4, 5, 5)
            c = Circulo(2)
            figuras = [r, t, c]
            for f in figuras:
                print(type(f).__name__, "Área:", f.area(), "Perímetro:", f.perimetro())

        elif opcion == "2":
            print("""
1. Agregar libro físico
2. Agregar libro digital
3. Listar libros
4. Prestar libro
5. Buscar por autor
""")
            op = input("Opción: ")

            if op == "1":
                biblioteca.agregar_libro(
                    Libro(
                        input("Título: "),
                        input("Autor: "),
                        int(input("Año: "))
                    )
                )

            elif op == "2":
                biblioteca.agregar_libro(
                    LibroDigital(
                        input("Título: "),
                        input("Autor: "),
                        int(input("Año: ")),
                        input("Formato: "),
                        float(input("Tamaño MB: "))
                    )
                )

            elif op == "3":
                biblioteca.listar_libros()

            elif op == "4":
                biblioteca.prestar_libro(input("Título: "))

            elif op == "5":
                biblioteca.buscar_por_autor(input("Autor: "))

        elif opcion == "3":
            expresion = input("Ingrese operación (ej: 10 / 2): ")
            print(calcular(expresion))

        elif opcion == "4":
            tipo = input("1.Texto  2.Binario: ")
            origen = input("Archivo origen: ")
            destino = input("Archivo destino: ")

            if tipo == "1":
                copiar_texto(origen, destino)
            else:
                copiar_binario(origen, destino)

            print("Archivo copiado")

        elif opcion == "5":
            equipos_a_json()

        elif opcion == "6":
            ejecutar_hilos()

        elif opcion == "0":
            print("Saliendo...")
            break

        else:
            print("Opción inválida")


menu()

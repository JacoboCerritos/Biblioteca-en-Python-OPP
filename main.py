
from datetime import datetime

class Libro:
    def __init__(self, titulo, autor, isbn, cantidad, disponible=True):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = disponible
        self.cantidad = cantidad

    def __str__(self):
        return(f"Título: {self.titulo}, Autor: {self.autor}, ISBN: {self.isbn}, Disponible: {self.disponible}, Cantidad: {self.cantidad}")
    
    def set_history_library_prestamo(self):
        if not hasattr(self, 'historial_prestamos'):
            self.historial_prestamos = []
        
        fecha_prestamo = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.historial_prestamos.append(fecha_prestamo)
        print(f"Libro '{self.titulo}' prestado el {fecha_prestamo}. Total préstamos: {len(self.historial_prestamos)}")

    def get_historial_prestamos(self):
        """Función que retorna el historial de préstamos"""
        if not hasattr(self, 'historial_prestamos'):
            return []
        return self.historial_prestamos
    
    def mostrar_historial(self):
        """Función que muestra el historial de préstamos"""
        historial = self.get_historial_prestamos()
        
        if not historial:
            print(f"No hay préstamos registrados para '{self.titulo}'")
            return
        
        print(f"\n=== Historial de préstamos para '{self.titulo}' ===")
        for i, fecha in enumerate(historial, 1):
            print(f"{i}. Prestado el: {fecha}")
        print(f"Total de préstamos: {len(historial)}")

    def prestar(self):
        if self.cantidad <= 0:
            print("No hay copias disponibles para prestar.")
            return
        
        self.cantidad -= 1
        self.set_history_library_prestamo()  
        if self.cantidad == 0:
            self.disponible = False
        else:
            self.disponible = True
    
    def devolver(self):
        self.cantidad += 1
        if self.cantidad > 0:
            self.disponible = True
        else:
            self.disponible = False

mi_libro = Libro("Cien Años de Soledad", "Gabriel García Márquez", "978-3-16-148410-0",5, True)
otro_libro = Libro("1984", "George Orwell", "978-0-452-28423-4", 0, False)

catalogo = [mi_libro, otro_libro]

mi_libro.prestar()
mi_libro.prestar()
mi_libro.prestar()
mi_libro.prestar()
mi_libro.prestar()
mi_libro.prestar()

print("\n" + "="*50)
print("Historial de préstamos:")
mi_libro.mostrar_historial()

# También puedes obtener el historial como lista
historial_lista = mi_libro.get_historial_prestamos()
print(f"\nHistorial como lista: {historial_lista}")

print("\n" + "="*50)
for libro in catalogo:
    print(libro.__str__())


class Libro:
    
    def __init__(self, titulo , autor, isbn, available):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.available = available
        
        
book_1 = Libro("100 años de soledad", "Gabriel Garcia Marquez", "9780307474728", True)
book_2 = Libro("El principito", "Saint-Exupetry", "9780156013987", False)


catalog = [book_1, book_2]

for libro in catalog:
    print(f"titulo: {libro.titulo}, Author: {libro.autor}, ISBN: {libro.isbn}, Available: {libro.available}")
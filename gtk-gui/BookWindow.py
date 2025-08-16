import gi
import requests
import json

gi.require_version("Gtk", "3.0")
from gi.repository import Gtk

class BookForm:
    def __init__(self):
        # Cargar la interfaz desde el archivo .glade
        self.builder = Gtk.Builder()
        self.builder.add_from_file("BookWindow.glade")
        self.builder.connect_signals(self)

        # Obtener referencias a los campos del formulario
        self.entry_title = self.builder.get_object("title")
        self.entry_author = self.builder.get_object("author")
        self.entry_publisher = self.builder.get_object("publisher")
        self.entry_price = self.builder.get_object("price")
        self.entry_pages = self.builder.get_object("pages")
        self.combo_language = self.builder.get_object("language")
        self.entry_isbn = self.builder.get_object("isbn")
        self.entry_description = self.builder.get_object("description")  # Suponiendo que sea la descripción
        self.button_save = self.builder.get_object("saveButton")

        # Mostrar la ventana principal
        self.window = self.builder.get_object("BookWindow")
        self.window.connect("destroy", Gtk.main_quit)
        # Llenar datos desde API
        self.liststoreBooks = self.builder.get_object("liststoreBooks")
        self.treeview = self.builder.get_object("books")
        self.load_books()
        self.window.show_all()
    
    def resetButton_clicked_cb(self, widget):
        self
    def reset(self):
        # Limpiar todos los campos
        self.entry_title.set_text("")
        self.entry_publisher.set_text("")
        self.entry_price.set_text("")
        self.entry_pages.set_text("")
        self.combo_language.set_active(0)  # Select 'Select' again
        self.entry_isbn.set_text("")
        self.entry_description.set_text("")
        self.entry_author.set_text("")

    def on_saveButton_clicked(self, widget):
        # Recoger los datos del formulario
        title = self.entry_title.get_text()
        author = self.entry_author.get_text()
        publisher = self.entry_publisher.get_text()
        price = self.entry_price.get_text()
        pages = self.entry_pages.get_text()
        isbn = self.entry_isbn.get_text()
        description = self.entry_description.get_text()

        # Obtener el idioma seleccionado
        language_iter = self.combo_language.get_active_iter()
        if language_iter is not None:
            language = self.combo_language.get_model()[language_iter][0]
        else:
            language = "Unknown"

        # Construir el payload
        data = {
            "title": title,
            "author": author,
            "publisher": publisher,
            "price": price,
            "pages": pages,
            "language": language,
            "isbn": isbn,
            "description": description
        }

        # Enviar la petición POST a la API
        try:
            response = requests.post("http://localhost:8080/restapi/books",
                                     headers={"Content-Type": "application/json"},
                                     data=json.dumps(data))
            if response.status_code == 201 or response.status_code == 200:
                print("Libro guardado con éxito.")
                self.reset()
                self.load_books()  # Recargar la lista de libros
            else:
                print(f"Error al guardar el libro: {response.status_code}")
                print(response.text)
        except requests.exceptions.RequestException as e:
            print(f"Error de conexión: {e}")

    def load_books(self):
        try:
            response = requests.get("http://localhost:8080/restapi/books")
            response.raise_for_status()
            books = response.json()   # Asumiendo que retorna lista de dicts

            # Limpiar store primero
            self.liststoreBooks.clear()

            for book in books:
                title = book.get("title", "")
                author = book.get("author", "")
                price = float(book.get("price", 0))
                pages = int(book.get("pages", 0))

                self.liststoreBooks.append([title, author, price, pages])

        except Exception as e:
            print("Error cargando libros:", e)

# Iniciar la aplicación
if __name__ == "__main__":
    app = BookForm()
    Gtk.main()

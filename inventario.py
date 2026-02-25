class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        self.id = id_producto
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

class Inventario:
    def __init__(self):
        self.productos = {}
        self.archivo = "Inventario.txt"
        self.cargar()

    def agregar(self, producto):
        if producto.id in self.productos:
            print ("Ese ID ya existe.")
        else:
            self.productos[producto.id] = producto
            print("Producto agregado.")

    def eliminar(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            print("Producto eliminado.")
        else:
            print("No existe ese producto.")

    def actualizar(self, id_producto, cantidad, precio):
         if id_producto in self.productos:
             self.productos[id_producto].cantidad = cantidad
             self.productos[id_producto].precio = precio
             print ("Producto actualizado.")
         else:
             print("Producto no encontrado.")


    def buscar(self, nombre):
        for p in self.productos.values():
            if nombre.lower() in p.nombre.lower():
                print (p.id, p.nombre, p.cantidad, p.precio)

    def mostrar(self):
        if not self.productos:
            print("Inventario vacio")
        else:
            for p in self.productos.values():
                print(p.id, p.nombre, p.cantidad, p.precio)

    def guardar(self):
        archivo = open(self.archivo, "w")
        for p in self.productos.values():
            linea = f"{p.id} {p.nombre} {p.cantidad} {p.precio}\n"
            archivo.write(linea)
        archivo.close()

    def cargar(self):
        try:
            archivo = open(self.archivo, "r")
            for linea in archivo:
                datos = linea.split()
                id_producto = datos[0]
                nombre = datos[1]
                cantidad = int(datos[2])
                precio =float (datos[3])
                self.productos[id_producto] = Producto(id_producto, nombre, cantidad, precio)
            archivo.close()
        except:
            pass

def menu():
        inv=Inventario()
        while True:
            print("\n---INVENTARIO ---")
            print("1 - Agregar")
            print("2 - Eliminar")
            print("3 - Actualizar")
            print("4 - Buscar por nombre")
            print("5 - Mostrar todos")
            print("6 - Guardar y salir")

            op = input ("Opcion:")
            if op == "1":
                idp = input("ID: ")
                nom = input("Nombre: ")
                cant = int(input("Cantidad: "))
                pre = float(input("Precio: "))
                inv.agregar(Producto(idp, nom, cant, pre))

            elif op == "2":
                inv.eliminar(input("ID a eliminar:"))

            elif op == "3":
                idp = input("ID a actualizar: ")
                cant = int(input("Nueva cantidad: "))
                pre = float(input("Nuevo precio: "))
                inv.actualizar(idp, cant, pre)

            elif op == "4":
                inv.buscar(input("Nombre a buscar: "))

            elif op == "5":
                inv.mostrar()

            elif op == "6":
                inv.guardar()
                print("Guardado.Fin del programa.")
                break
            else:
                print("Opcion invalida.")
menu()

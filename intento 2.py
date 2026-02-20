centinela = 0
clientes = []

class Cliente:
    def __init__(self,  cedula, nombre):
        self.nombre = nombre
        self.cedula = cedula

while centinela == 0:
    accion = int(input("¿Qué acción desea realizar? (1:agregar, 2:eliminar, 3:mostrar, 4:salir): "))

    match accion:
        case 1:
            nombre_cliente = input("Ingrese el nombre del cliente: ")
            cedula_cliente = input("Ingrese la cédula del cliente: ")
            nuevo_cliente = Cliente(cedula_cliente, nombre_cliente)
            clientes.append(nuevo_cliente)

        case 2:
            cedula_cliente = input("Ingrese la cédula del cliente a eliminar: ")
            for cliente in clientes:
                if cliente.cedula == cedula_cliente:
                    clientes.remove(cliente)
                    break

        case 3:
            for cliente in clientes:
                cliente_a_buscar = input("Ingrese la cédula o el nombre del cliente a mostrar: ")
                if cliente.cedula == cliente_a_buscar or cliente.nombre == cliente_a_buscar:
                    print(f"Nombre: {cliente.nombre}, Cédula: {cliente.cedula}")
                else:
                    print("No se tiene registro de ese cliente.")

        case 4:
            centinela = 1

        case _:
            print("Opción no válida. Por favor, intente de nuevo.")
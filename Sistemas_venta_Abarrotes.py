
# ===============================
# SISTEMA DE VENTAS De  ABARROTES
# ================================

clientes = ()
productos = ()
ventas = ()

# -----------------------------
# CLIENTES
# -----------------------------
# registramos los datos personales de los clientes 

def registrar_cliente():
    print("\nRegistrar Cliente")
    dni = input("DNI: ")
    existe = False
    for c in clientes:
        if c['dni'] == dni:
            existe = True
            break
    if existe:
        print("Cliente ya registrado.")
    else:
        nombre = input("Nombre: ")
        apellido = input("Apellido: ")
        telefono = input("Teléfono: ")
        clientes.append({"dni": dni, "nombre": nombre, "apellido": apellido, "telefono": telefono})
        print("Cliente registrado.")

def editar_cliente():
    print("\nEditar Cliente")
    dni = input("DNI del cliente: ")
    for c in clientes:
        if c['dni'] == dni:
            nuevo_nombre = input("Nuevo nombre: ")
            nuevo_apellido = input("Nuevo apellido: ")
            nuevo_telefono = input("Nuevo teléfono: ")
            if nuevo_nombre != "":
                c['nombre'] = nuevo_nombre
            if nuevo_apellido != "":
                c['apellido'] = nuevo_apellido
            if nuevo_telefono != "":
                c['telefono'] = nuevo_telefono
            print("Cliente editado.")
            return
    print("Cliente no encontrado.")

def listar_clientes():
    print("\nLista de Clientes")
    if len(clientes) == 0:
        print("No hay clientes.")
    else:
        i = 1
        for c in clientes:
            print(f"{i}. {c['nombre']} {c['apellido']} - DNI: {c['dni']} - Tel: {c['telefono']}")
            i += 1

# -----------------------------
# PRODUCTOS
# -----------------------------
def registrar_producto():
    print("\nRegistrar Producto")
    nombre = input("Nombre: ")
    existe = False
    for p in productos:
        if p['nombre'].lower() == nombre.lower():
            existe = True
            break
    if existe:
        print("Producto ya existe.")
    else:
        precio = float(input("Precio: "))
        stock = int(input("Stock: "))
        productos.append({"nombre": nombre, "precio": precio, "stock": stock})
        print("Producto registrado.")

def editar_producto():
    print("\nEditar Producto")
    nombre = input("Nombre del producto: ")
    for p in productos:
        if p['nombre'].lower() == nombre.lower():
            nuevo_precio = input("Nuevo precio: ")
            nuevo_stock = input("Nuevo stock: ")
            if nuevo_precio != "":
                p['precio'] = float(nuevo_precio)
            if nuevo_stock != "":
                p['stock'] = int(nuevo_stock)
            print("Producto editado.")
            return
    print("Producto no encontrado.")

def listar_productos():
    print("\nLista de Productos")
    if len(productos) == 0:
        print("No hay productos.")
    else:
        i = 1
        for p in productos:
            print(f"{i}. {p['nombre']} - Precio: S/ {p['precio']} - Stock: {p['stock']}")
            i += 1

# -----------------------------
# VENTAS ()
# -----------------------------
def registrar_venta():
    print("\nRegistrar Venta")
    dni = input("DNI del cliente: ")
    cliente = None
    for c in clientes:
        if c['dni'] == dni:
            cliente = c
            break
    if cliente is None:
        print("Cliente no encontrado.")
        return
    
    nombre_prod = input("Producto: ")
    producto = None
    for p in productos:
        if p['nombre'].lower() == nombre_prod.lower():
            producto = p
            break
    if producto is None:
        print("Producto no encontrado.")
        return
    
    cantidad = int(input("Cantidad: "))
    if cantidad > producto['stock']:
        print("Stock insuficiente.")
        return
    
    total = cantidad * producto['precio']
    ventas.append({"cliente": cliente['nombre'] + " " + cliente['apellido'], "producto": producto['nombre'], "cantidad": cantidad, "total": total})
    producto['stock'] -= cantidad
    print("Venta registrada. Total: S/", total)

def editar_venta():
    listar_ventas()
    if len(ventas) == 0:
        return
    num = int(input("Número de venta a editar: "))
    if num < 1 or num > len(ventas):
        print("Número inválido.")
        return
    venta = ventas[num - 1]
    nueva_cantidad = input("Nueva cantidad: ")
    if nueva_cantidad != "":
        nueva_cantidad = int(nueva_cantidad)
        for p in productos:
            if p['nombre'] == venta['producto']:
                if nueva_cantidad > (p['stock'] + venta['cantidad']):
                    print("Stock insuficiente.")
                    return
                p['stock'] += venta['cantidad']  # devolver stock anterior
                p['stock'] -= nueva_cantidad
                venta['cantidad'] = nueva_cantidad
                venta['total'] = nueva_cantidad * p['precio']
                print("Venta editada.")
                return

def listar_ventas():
    print("\nLista de Ventas")
    if len(ventas) == 0:
        print("No hay ventas.")
    else:
        i = 1
        for v in ventas:
            print(f"{i}. Cliente: {v['cliente']} - Producto: {v['producto']} - Cantidad: {v['cantidad']} - Total: S/ {v['total']}")
            i += 1

# -----------------------------
# MENÚS
# -----------------------------
def menu_clientes():
    while True:
        print("\n--- CLIENTES ---")
        print("1. Registrar")
        print("2. Editar")
        print("3. Listar")
        print("4. Volver")
        op = input("Opción: ")
        if op == "1":
            registrar_cliente()
        elif op == "2":
            editar_cliente()
        elif op == "3":
            listar_clientes()
        elif op == "4":
            break

def menu_productos():
    while True:
        print("\n--- PRODUCTOS ---")
        print("1. Registrar")
        print("2. Editar")
        print("3. Listar")
        print("4. Volver")
        op = input("Opción: ")
        if op == "1":
            registrar_producto()
        elif op == "2":
            editar_producto()
        elif op == "3":
            listar_productos()
        elif op == "4":
            break

def menu_ventas():
    while True:
        print("\n--- VENTAS ---")
        print("1. Registrar")
        print("2. Editar")
        print("3. Listar")
        print("4. Volver")
        op = input("Opción: ")
        if op == "1":
            registrar_venta()
        elif op == "2":
            editar_venta()
        elif op == "3":
            listar_ventas()
        elif op == "4":
            break

def menu_principal():
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Clientes")
        print("2. Productos")
        print("3. Ventas")
        print("4. Salir")
        op = input("Opción: ")
        if op == "1":
            menu_clientes()
        elif op == "2":
            menu_productos()
        elif op == "3":
            menu_ventas()
        elif op == "4":
            print("Saliendo...")
            break
        
menu_principal()
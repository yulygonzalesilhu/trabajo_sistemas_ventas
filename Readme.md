# 🛒 Sistema de Ventas de Abarrotes

**Integrantes:**  
- **Yuly Gonzales Ilhua**  
- **Andrea Trujillo Dávila**  
- **María Daza Ursúa**  

**Fecha:** Agosto 2025

---

## 📖 Descripción

Este proyecto es un **Sistema de Ventas de Abarrotes** desarrollado en **Python**, que permite gestionar de forma sencilla **clientes, productos y ventas** desde la línea de comandos.  
Es ideal como ejemplo educativo de cómo usar **listas, diccionarios, funciones y menús interactivos** para crear una aplicación funcional sin base de datos.

---

## 🎯 Objetivos

- **Registrar y administrar** información de clientes.
- **Controlar el inventario** de productos con precios y stock.
- **Registrar ventas** actualizando automáticamente el stock.
- Permitir **editar y listar** registros de clientes, productos y ventas.
- Mantener un flujo de uso amigable mediante **menús interactivos**.

---

## ⚙️ Funcionalidades

### 1. Gestión de Clientes
- **Registrar**: DNI, nombre, apellido y teléfono.  
- **Editar**: modificar datos de un cliente ya registrado.  
- **Listar**: mostrar todos los clientes en orden de registro.  

### 2. Gestión de Productos
- **Registrar**: nombre, precio y stock inicial.  
- **Editar**: actualizar precio o stock.  
- **Listar**: mostrar todos los productos con su precio y stock disponible.  

### 3. Registro de Ventas
- **Registrar**: venta de un producto a un cliente, calculando el total y reduciendo el stock.  
- **Editar**: cambiar la cantidad de un producto vendido (verifica stock disponible).  
- **Listar**: mostrar todas las ventas realizadas con cliente, producto, cantidad y total.  

---

## 📂 Estructura del Script

El script está organizado en **bloques de funciones** y **menús**:

1. **Funciones para Clientes**:  
   - `registrar_cliente()`  
   - `editar_cliente()`  
   - `listar_clientes()`  

2. **Funciones para Productos**:  
   - `registrar_producto()`  
   - `editar_producto()`  
   - `listar_productos()`  

3. **Funciones para Ventas**:  
   - `registrar_venta()`  
   - `editar_venta()`  
   - `listar_ventas()`  

4. **Menús Interactivos**:  
   - `menu_clientes()`  
   - `menu_productos()`  
   - `menu_ventas()`  
   - `menu_principal()`  

---

## 🚀 Ejecución del programa

1. **Requisitos previos**
   - Tener **Python 3** instalado.
   - Guardar el script en un archivo llamado `ventas.py` (o nombre similar).

2. **Ejecutar el script**
   ```bash
   python ventas.py

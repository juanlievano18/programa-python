# ==========================================
# SISTEMA DE VENTAS - CINE FULL
# Fase 5 - UNAD
# Estudiante: Juan Felipe Lievano Atara
# Grupo: Individual
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
# Código fuente: Autoría propia
# ==========================================

from datetime import datetime


FILAS = 5
ASIENTOS_POR_FILA = 10


def inicializar_sala():
    """Crea una sala de 5 filas con 10 asientos disponibles."""
    return [[0] * ASIENTOS_POR_FILA for _ in range(FILAS)]


def mostrar_sala(sala):
    """Muestra el estado actual de todos los asientos."""
    print("\n========== ESTADO DE LA SALA ==========")
    print("D = Disponible | V = Vendido | R = Reservado")
    print("       ", end="")

    for asiento in range(1, ASIENTOS_POR_FILA + 1):
        print(f"A{asiento:<3}", end="")

    print()

    for fila in range(FILAS):
        print(f"Fila {fila + 1} ", end="")

        for estado in sala[fila]:
            simbolo = "D" if estado == 0 else "V" if estado == 1 else "R"
            print(f"{simbolo:<4}", end="")

        print()


def validar_asiento(fila, asiento):
    """Verifica que la fila y el asiento estén dentro del rango válido."""
    if 1 <= fila <= FILAS and 1 <= asiento <= ASIENTOS_POR_FILA:
        return 1
    return 0


def obtener_precio(fila):
    """Determina el precio de la entrada según la fila."""
    if fila in (1, 2):
        return 8000
    if fila in (3, 4):
        return 6000
    if fila == 5:
        return 4000
    return 0


def vender_asiento(sala, fila, asiento):
    """Vende un asiento disponible y retorna su precio."""
    if validar_asiento(fila, asiento) == 0:
        return 0

    indice_fila = fila - 1
    indice_asiento = asiento - 1

    if sala[indice_fila][indice_asiento] == 0:
        sala[indice_fila][indice_asiento] = 1
        return obtener_precio(fila)

    return 0


def devolver_asiento(sala, fila, asiento):
    """
    Cambia un asiento vendido a reservado y calcula la penalidad del 20%.
    Cuando se procesa nuevamente, completa la devolución y libera el asiento.
    """
    if validar_asiento(fila, asiento) == 0:
        return 0

    indice_fila = fila - 1
    indice_asiento = asiento - 1
    precio_base = obtener_precio(fila)

    if sala[indice_fila][indice_asiento] == 1:
        sala[indice_fila][indice_asiento] = 2
        return precio_base * 0.20

    if sala[indice_fila][indice_asiento] == 2:
        sala[indice_fila][indice_asiento] = 0
        return -1

    return 0


def solicitar_datos_cliente():
    """Solicita y valida los datos básicos del cliente."""
    nombre = input("Ingrese el nombre del cliente: ").strip()
    documento = input("Ingrese el documento del cliente: ").strip()

    if nombre == "" or documento == "":
        print("Error: el nombre y el documento son obligatorios.")
        return None, None

    return nombre, documento


def registrar_movimiento(registro, tipo, nombre, documento, fila, asiento,
                        precio=0, penalidad=0, valor_devuelto=0):
    """Agrega un movimiento a la lista de registro del día."""
    movimiento = {
        "tipo": tipo,
        "nombre": nombre,
        "documento": documento,
        "fila": fila,
        "asiento": asiento,
        "precio": precio,
        "penalidad": penalidad,
        "valor_devuelto": valor_devuelto,
        "fecha_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    registro.append(movimiento)


def mostrar_registro(registro):
    """Muestra las ventas y devoluciones registradas."""
    print("\n========== REGISTRO DEL DIA ==========")

    if not registro:
        print("No hay movimientos registrados.")
        return

    for movimiento in registro:
        tipo = movimiento["tipo"]
        print(f"Fecha: {movimiento['fecha_hora']}")
        print(f"Tipo: {tipo}")
        print(f"Cliente: {movimiento['nombre']}")
        print(f"Documento: {movimiento['documento']}")
        print(f"Fila: {movimiento['fila']} - Asiento: {movimiento['asiento']}")

        if tipo == "Venta":
            print(f"Precio pagado: ${movimiento['precio']:,.0f}")
        elif tipo == "Solicitud de devolución":
            print(f"Penalidad del 20%: ${movimiento['penalidad']:,.0f}")
        else:
            print(f"Valor devuelto: ${movimiento['valor_devuelto']:,.0f}")

        print("-" * 42)


def cargar_datos_prueba(sala, registro):
    """Carga datos inventados para mostrar el funcionamiento al iniciar."""
    datos = [
        ("Ana María Gómez", "1012345678", 1, 1),
        ("Carlos Pérez", "1023456789", 2, 5),
        ("Laura Torres", "1034567890", 3, 8),
        ("Pedro Ramírez", "1045678901", 5, 3),
    ]

    ingreso_neto = 0
    total_penalidades = 0

    for nombre, documento, fila, asiento in datos:
        precio = vender_asiento(sala, fila, asiento)

        if precio > 0:
            ingreso_neto += precio
            registrar_movimiento(
                registro, "Venta", nombre, documento,
                fila, asiento, precio=precio
            )

    # Pedro solicita la devolución de su asiento: queda reservado.
    penalidad = devolver_asiento(sala, 5, 3)
    if penalidad > 0:
        total_penalidades += penalidad
        registrar_movimiento(
            registro, "Solicitud de devolución", "Pedro Ramírez",
            "1045678901", 5, 3, penalidad=penalidad
        )

    print("Se cargaron datos inventados de prueba.")
    return ingreso_neto, total_penalidades, 4


def menu_principal():
    """Ejecuta el menú principal del sistema Cine Full."""
    sala_cine = inicializar_sala()
    registro = []

    ingreso_neto = 0
    total_penalidades = 0
    total_ventas = 0
    total_devoluciones = 0
    opcion = 0

    # Cargar datos de prueba
    ingreso_neto, total_penalidades, total_ventas = cargar_datos_prueba(sala_cine, registro)

    while opcion != 5:
        print("\n================================")
        print("         MENU: CINE FULL")
        print("================================")
        print("1. Venta de Asiento")
        print("2. Recolección/Devolución de Asiento")
        print("3. Mostrar Estado de la Sala")
        print("4. Mostrar Registro del Día")
        print("5. Salir")
        print("================================")

        try:
            opcion = int(input("¿Cuál es su opción? "))
        except ValueError:
            print("Error: debe ingresar un número.")
            continue

        if opcion == 1:
            print("\n--- VENTA DE ENTRADAS ---")
            nombre, documento = solicitar_datos_cliente()

            if nombre is None:
                continue

            try:
                fila = int(input("Ingrese la fila (1-5): "))
                asiento = int(input("Ingrese el asiento (1-10): "))
            except ValueError:
                print("Error: fila y asiento deben ser números.")
                continue

            precio = vender_asiento(sala_cine, fila, asiento)

            if precio > 0:
                ingreso_neto += precio
                total_ventas += 1
                registrar_movimiento(
                    registro, "Venta", nombre, documento,
                    fila, asiento, precio=precio
                )
                print(f"Venta exitosa. Precio: ${precio:,.0f}")
            else:
                print("Error: asiento inválido o no disponible.")

        elif opcion == 2:
            print("\n--- DEVOLUCIÓN DE ASIENTO ---")
            nombre, documento = solicitar_datos_cliente()

            if nombre is None:
                continue

            try:
                fila = int(input("Ingrese la fila (1-5): "))
                asiento = int(input("Ingrese el asiento (1-10): "))
            except ValueError:
                print("Error: fila y asiento deben ser números.")
                continue

            resultado = devolver_asiento(sala_cine, fila, asiento)

            if resultado > 0:
                total_penalidades += resultado
                registrar_movimiento(
                    registro, "Solicitud de devolución", nombre, documento,
                    fila, asiento, penalidad=resultado
                )
                print("Devolución solicitada correctamente.")
                print(f"Penalidad del 20%: ${resultado:,.0f}")
                print("El asiento queda reservado.")

            elif resultado == -1:
                precio_base = obtener_precio(fila)
                valor_devuelto = precio_base * 0.80
                ingreso_neto -= valor_devuelto
                total_devoluciones += 1
                registrar_movimiento(
                    registro, "Devolución completada", nombre, documento,
                    fila, asiento, valor_devuelto=valor_devuelto
                )
                print("Devolución completada.")
                print(f"Dinero devuelto: ${valor_devuelto:,.0f}")
                print("El asiento vuelve a estar disponible.")

            else:
                print("El asiento no se puede procesar.")

        elif opcion == 3:
            mostrar_sala(sala_cine)

        elif opcion == 4:
            mostrar_registro(registro)

        elif opcion == 5:
            print("\n========== RESUMEN DEL DÍA ==========")
            print(f"Venta(s) realizada(s): {total_ventas}")
            print(f"Devolución(es) completada(s): {total_devoluciones}")
            print(f"Ingreso total neto: ${ingreso_neto:,.0f}")
            print(f"Total de penalidades: ${total_penalidades:,.0f}")
            print("Gracias por utilizar Cine Full.")
            print("=====================================")

        else:
            print("Opción no reconocida. Intente nuevamente.")


if __name__ == "__main__":
    menu_principal()

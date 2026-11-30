
"""
Diccionario de registros del sensor BME680.
Organizacion de direcciones y funciones del datasheet.
"""

mapa_bme680 = {
    "0x70": {
        "nombre": "CTRL_GAS_0",
        "funcion": "Control del calentador de gas"
    },
    "0x71": {
        "nombre": "CTRL_GAS_1",
        "funcion": "Control de medicion de gas"
    },
    "0x72": {
        "nombre": "CTRL_HUM",
        "funcion": "Sobremuestreo de humedad"
    },
    "0x73": {
        "nombre": "STATUS",
        "funcion": "Estado del sensor"
    },
    "0x74": {
        "nombre": "CTRL_MEAS",
        "funcion": "Control de temperatura y presion"
    },
    "0x75": {
        "nombre": "CONFIG",
        "funcion": "Configuracion del filtro IIR"
    },
    "0x1F": {
        "nombre": "PRESS_MSB",
        "funcion": "Byte alto de presion"
    },
    "0x20": {
        "nombre": "PRESS_LSB",
        "funcion": "Byte bajo de presion"
    },
    "0x21": {
        "nombre": "PRESS_XLSB",
        "funcion": "Byte adicional de presion"
    },
    "0x22": {
        "nombre": "TEMP_MSB",
        "funcion": "Byte alto de temperatura"
    },
    "0x23": {
        "nombre": "TEMP_LSB",
        "funcion": "Byte bajo de temperatura"
    },
    "0x24": {
        "nombre": "TEMP_XLSB",
        "funcion": "Byte adicional de temperatura"
    },
    "0x25": {
        "nombre": "HUM_MSB",
        "funcion": "Byte alto de humedad"
    },
    "0x26": {
        "nombre": "HUM_LSB",
        "funcion": "Byte bajo de humedad"
    },
    "0x2A": {
        "nombre": "GAS_MSB",
        "funcion": "Byte alto de resistencia del gas"
    },
    "0x2B": {
        "nombre": "GAS_LSB",
        "funcion": "Byte bajo de resistencia del gas"
    },
    "0xD0": {
        "nombre": "CHIP_ID",
        "funcion": "Identificador del dispositivo",
        "valor_esperado": "0x61"
    },
    "0xE0": {
        "nombre": "RESET",
        "funcion": "Registro de reinicio"
    }
}

MAX_CONSULTAS = 5


def buscar_registro(entrada):
    """Busca un registro por direccion o nombre."""

    clave = entrada.strip()

    if clave.lower().startswith("0x"):
        clave = "0x" + clave[2:].upper()
    else:
        clave = clave.upper()

    if clave in mapa_bme680:
        return clave, mapa_bme680.get(clave)

    for direccion, datos in mapa_bme680.items():
        if datos.get("nombre", "").upper() == clave:
            return direccion, datos

    return None, None


def main():
    """Ejecuta el sistema de consulta del BME680."""

    consultas = 0

    print("SISTEMA DE CONSULTA BME680")
    print("Ingrese una direccion hexadecimal o nombre de registro.")
    print("Escriba 'salir' para terminar.")

    while consultas < MAX_CONSULTAS:
        entrada = input("\nDireccion o nombre: ").strip()

        if entrada.lower() == "salir":
            break

        consultas += 1
        direccion, registro = buscar_registro(entrada)

        if registro is not None:
            print("\nDireccion:", direccion)

            for campo, valor in registro.items():
                print(f"{campo}: {valor}")
        else:
            print("Error: registro no encontrado.")

        print(
            f"Consultas realizadas: {consultas}/{MAX_CONSULTAS}"
        )

    if consultas >= MAX_CONSULTAS:
        print("Limite maximo de consultas alcanzado.")


if __name__ == "__main__":
    main()

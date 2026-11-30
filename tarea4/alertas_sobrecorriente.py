
"""
Procesamiento de alertas por sobrecorriente.
Busqueda optimizada mediante conjuntos y PEP 8.
"""

historial_corriente = [
    1.5, 2.0, 12.8, 4.5, 30.2, 1.1
] * 5000

lecturas_criticas = set(historial_corriente)

LIMITE_CORRIENTE = 25.0


def verificar_sobrecorriente(valor):
    """Verifica la existencia y el limite de una lectura."""

    existe = valor in lecturas_criticas

    if existe and valor > LIMITE_CORRIENTE:
        print("ALERTA DE SOBRECORRIENTE")

    return existe


def ejecutar_pruebas():
    """Ejecuta tres pruebas funcionales del sistema."""

    print("SISTEMA DE ALERTAS POR SOBRECORRIENTE")

    pruebas = [12.8, 20.0, 30.2]

    for numero, lectura in enumerate(pruebas, start=1):
        resultado = verificar_sobrecorriente(lectura)

        print(f"\nPrueba {numero}")
        print(f"Lectura: {lectura} A")
        print(f"Existe en el historial: {resultado}")

        if resultado and lectura > LIMITE_CORRIENTE:
            print("Estado: Sobrecorriente detectada")
        else:
            print("Estado: Sin alerta")


def main():
    """Ejecuta las pruebas del sistema."""

    ejecutar_pruebas()


if __name__ == "__main__":
    main()

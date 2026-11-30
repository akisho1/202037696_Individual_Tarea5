
"""
Simulacion del control de caudal en una
destiladora de bioetanol.
"""


def controlar_caudal(caudal):
    """Controla el caudal durante un maximo de 50 ciclos."""

    for ciclo in range(50):
        print(f"\nCiclo {ciclo + 1}")
        print(f"Caudal actual: {caudal:.2f} L/min")

        if caudal > 25:
            print("VALIDACION: Lote descartado por turbulencia")
            break

        elif caudal < 12:
            print("Ajuste: Abriendo electroválvula de entrada")
            caudal += 1.5

        elif 12 <= caudal <= 18:
            print("Ajuste: Caudal en zona optima")
            caudal += 0.1

        else:
            print("Ajuste: Cerrando compuerta por exceso de flujo")
            caudal -= 2.0

    else:
        print("\nLimite de 50 ciclos alcanzado.")

    print(f"Caudal final: {caudal:.2f} L/min")


def main():
    """Solicita el caudal inicial y ejecuta la simulacion."""

    caudal_inicial = float(
        input("Ingrese el caudal inicial (L/min): ")
    )

    controlar_caudal(caudal_inicial)


if __name__ == "__main__":
    main()

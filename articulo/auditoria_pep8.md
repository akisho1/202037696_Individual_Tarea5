
# Auditoría y normalización PEP 8

## Tarea 2: Control de caudal

**Problema original:**

La indentación de las estructuras de control no
permitía ejecutar correctamente el código.

```python
for ciclo in range (50):
if caudal > 25:
print("Lote descartado")
break
```

**Código normalizado:**

```python
for ciclo in range(50):
    if caudal > 25:
        print("Lote descartado")
        break
```

## Tarea 3: Diccionario BME680

**Problema original:**

Se identificaron claves duplicadas y elementos
que no estaban organizados correctamente.

```python
"0x60": {
    "status": True,
    "calib_val": 12
},
"0x60": [
    "status", False,
    "calib_val", 14
]
```

**Código normalizado:**

```python
"0x70": {
    "nombre": "CTRL_GAS_0",
    "funcion": "Control del calentador de gas"
},
"0x71": {
    "nombre": "CTRL_GAS_1",
    "funcion": "Control de medicion de gas"
}
```

## Tarea 4: Alertas por sobrecorriente

**Problema original:**

Se utilizaron identificadores extensos y una
búsqueda lineal que recorría el historial completo.

```python
EXISTE = False

for LECTURA in HISTORIAL:
    if LECTURA == VALOR:
        EXISTE = True
```

**Código normalizado y optimizado:**

```python
lecturas_criticas = set(historial_corriente)

def verificar_sobrecorriente(valor):
    existe = valor in lecturas_criticas

    if existe and valor > LIMITE_CORRIENTE:
        print("ALERTA DE SOBRECORRIENTE")

    return existe
```

## Conclusión de la auditoría

La revisión permitió normalizar los tres módulos
mediante la aplicación de buenas prácticas de
programación PEP 8. Se corrigieron problemas de
indentación, organización de estructuras de datos
y nomenclatura. Asimismo, se optimizó la búsqueda
de lecturas de corriente mediante conjuntos,
mejorando la eficiencia de las consultas.

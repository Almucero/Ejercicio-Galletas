# Galletas-De-La-Abuela-Maria

Control difuso de un horno con FuzzyCLIPS (Máster FP en IA y Big Data).

## Contenido

| Archivo / carpeta | Descripción |
|---|---|
| `RESOLUCION_MANUAL.md` | Difusificación, inferencia, agregación y desdifusificación (MOM y COG) |
| `graficas/` | Funciones de pertenencia y agregación |
| `fuzzyclips/galletas.clp` | Base de conocimiento y hechos en FuzzyCLIPS |
| `calcular_y_graficar.py` | Cálculo numérico y generación de gráficas |
| `capturas/` | Salida de la ejecución en FuzzyCLIPS |
| `resultados_calculo.txt` | Resumen numérico |

## Resultados (índice cromático = 6)

| Método | Temperatura |
|---|---|
| Media de los máximos (MOM) | **230 °C** |
| Centro de gravedad (COG) | **≈ 206.25 °C** (FuzzyCLIPS ≈ 206.20 °C) |

## Cómo ejecutar FuzzyCLIPS

Con `fzclipscmd.exe` (incluido en FuzzyCLIPS 6.10d):

```text
(clear)
(load "fuzzyclips/galletas.clp")
(reset)
(run)
```

## Cómo regenerar las gráficas

```bash
python calcular_y_graficar.py
```

Requisitos: `matplotlib`, `numpy`.

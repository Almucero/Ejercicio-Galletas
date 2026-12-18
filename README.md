# Ejercicio-Galletas

Control difuso del horno de las galletas de la abuela María (FuzzyCLIPS).

## Contenido

- `Resolucion.md`: resolución manual, gráficas, código y captura
- `galletas.clp`: base de conocimiento y hechos
- `grafica_indice.png`, `grafica_temperatura.png`, `grafica_agregacion.png`
- `captura_fuzzyclips.png`

## Resultados (índice cromático = 6)

| Método | Temperatura |
|---|---|
| Media de los máximos | 230 °C |
| Centro de gravedad | 206.25 °C (FuzzyCLIPS: 206.20 °C) |

## Cómo ejecutar

```text
(clear)
(load "galletas.clp")
(reset)
(run)
```

# Resolución

Índice cromático de entrada: **x = 6**.

## Conjuntos difusos

Entrada (índice cromático):

- un poco crudas: (1/0, 1/4, 0.5/6, 0/7)
- medio hechas: (0/3, 1/5, 1/6, 0/8)
- doraditas: (0/5, 1/7, 1/10)

Salida (temperatura, °C):

- baja: (0/150, 1/160, 1/180, 0/190)
- media: (0/170, 1/190, 1/210, 0/230)
- alta: (0/210, 1/220, 1/240, 0/250)

![Índice cromático](grafica_indice.png)

![Temperatura](grafica_temperatura.png)

## Reglas

- Si un poco crudas, entonces temperatura media
- Si medio hechas, entonces temperatura alta
- Si doraditas, entonces temperatura baja

## Difusificación (x = 6)

- un poco crudas: **0.5** (dato del enunciado)
- medio hechas: **1.0** (dato del enunciado)
- doraditas: de 5 (μ=0) a 7 (μ=1) → (6-5)/(7-5) = **0.5**

## Inferencia y agregación

Se recorta cada salida al grado de activación y se unen con el máximo:

- media recortada a 0.5
- alta recortada a 1.0
- baja recortada a 0.5

El máximo de la agregación es 1.0, en el tramo **[220, 240] °C**.

![Agregación](grafica_agregacion.png)

## Desdifusificación

Media de los máximos:

```
MOM = (220 + 240) / 2 = 230 °C
```

Centro de gravedad:

```
COG = ∫ T · μ(T) dT / ∫ μ(T) dT ≈ 206.25 °C
```

## FuzzyCLIPS

`moment-defuzzify` da el centro de gravedad. `maximum-defuzzify` da la media de los máximos.

```text
Centro de gravedad: 206.2010656370844 C
Media de los maximos: 230.0 C
```

![Captura FuzzyCLIPS](captura_fuzzyclips.png)

Los resultados de FuzzyCLIPS coinciden con los cálculos manuales.

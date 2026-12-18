# Galletas de la abuela María

Control difuso del horno con un sistema experto en FuzzyCLIPS.

Índice cromático de entrada: **x = 6**. En FuzzyCLIPS se representa con `(PI 0 6)`, que es el valor nítido 6.

## Contenido del repositorio

- `README.md`: resolución manual, gráficas, ejecución y comparación
- `galletas.clp`: base de conocimiento y base de hechos
- `graficas/`: funciones de pertenencia y agregación
- `capturas/`: captura de la ejecución en FuzzyCLIPS

## Conjuntos difusos

La notación `μ/x` indica que, para el valor `x`, el grado de pertenencia es `μ`.

### Entrada: índice cromático (0 = cruda, 10 = chamuscada)

- un poco crudas: (1/0, 1/4, 0.5/6, 0/7)
- medio hechas: (0/3, 1/5, 1/6, 0/8)
- doraditas: (0/5, 1/7, 1/10)

![Funciones de pertenencia del índice cromático](graficas/grafica_indice.png)

### Salida: temperatura del horno (°C)

- baja: (0/150, 1/160, 1/180, 0/190)
- media: (0/170, 1/190, 1/210, 0/230)
- alta: (0/210, 1/220, 1/240, 0/250)

![Funciones de pertenencia de la temperatura](graficas/grafica_temperatura.png)

## Reglas

- Si un poco crudas, entonces temperatura media
- Si medio hechas, entonces temperatura alta
- Si doraditas, entonces temperatura baja

## Resolución manual

### Difusificación (x = 6)

- un poco crudas: el enunciado da **0.5/6**, así que μ = **0.5**
- medio hechas: el tramo [5, 6] vale 1, así que μ = **1.0**
- doraditas: de 5 (μ = 0) a 7 (μ = 1) es lineal:

```
μ_doraditas(6) = (6 - 5) / (7 - 5) = 1/2 = 0.5
```

### Inferencia

Cada regla tiene un solo antecedente, así que el grado de disparo es el de la difusificación. Se usa implicación de Mamdani (recorte por mínimo):

- media recortada a 0.5
- alta recortada a 1.0
- baja recortada a 0.5

Conjuntos de salida recortados:

- baja: sube de 150 a 155 hasta 0.5, se mantiene en 0.5 hasta 185 y baja a 0 en 190
- media: sube de 170 a 180 hasta 0.5, se mantiene en 0.5 hasta 220 y baja a 0 en 230
- alta: coincide con el conjunto original, porque el disparo es 1.0

### Agregación

Se unen los tres consecuentes recortados con el máximo:

```
μ_agg(T) = max(μ'_baja(T), μ'_media(T), μ'_alta(T))
```

El conjunto agregado queda así:

| Intervalo | μ_agg(T) |
|---|---|
| [150, 155] | (T - 150) / 10 |
| [155, 215] | 0.5 |
| [215, 220] | (T - 210) / 10 |
| [220, 240] | 1.0 |
| [240, 250] | (250 - T) / 10 |

El máximo de la agregación es 1.0, en el tramo **[220, 240] °C**.

![Agregación y desdifusificación](graficas/grafica_agregacion.png)

### Desdifusificación: media de los máximos

El máximo se alcanza en todo el tramo [220, 240]:

```
MOM = (220 + 240) / 2 = 230 °C
```

### Desdifusificación: centro de gravedad

```
COG = ∫ T · μ(T) dT  /  ∫ μ(T) dT
```

Áreas de cada tramo:

```
A1 = ∫_150^155 (T-150)/10 dT = 1.25
A2 = ∫_155^215 0.5 dT         = 30
A3 = ∫_215^220 (T-210)/10 dT = 3.75
A4 = ∫_220^240 1 dT           = 20
A5 = ∫_240^250 (250-T)/10 dT = 5

∫ μ(T) dT = 1.25 + 30 + 3.75 + 20 + 5 = 60
```

Momentos de cada tramo:

```
M1 = ∫_150^155 T · (T-150)/10 dT = 575/3
M2 = ∫_155^215 T · 0.5 dT         = 5550
M3 = ∫_215^220 T · (T-210)/10 dT = 2450/3
M4 = ∫_220^240 T dT               = 4600
M5 = ∫_240^250 T · (250-T)/10 dT = 3650/3

∫ T · μ(T) dT = 575/3 + 5550 + 2450/3 + 4600 + 3650/3 = 12375
```

```
COG = 12375 / 60 = 206.25 °C
```

## FuzzyCLIPS

El código está en `galletas.clp`. Define las dos variables difusas, el hecho de entrada con índice 6 y las tres reglas. La regla final, con salience -1, desdifusifica cuando ya se han disparado las reglas de control.

`moment-defuzzify` calcula el centro de gravedad. `maximum-defuzzify` calcula la media de los máximos.

```clips
(deffacts hechos_iniciales
  (indice_cromatico (PI 0 6))
)
```

### Cómo ejecutar

En FuzzyCLIPS, con `galletas.clp` en el directorio de trabajo:

```text
(clear)
(load "galletas.clp")
(reset)
(run)
```

### Captura de la ejecución

![Captura de la ejecución en FuzzyCLIPS](capturas/captura_fuzzyclips.png)

```text
Centro de gravedad (moment-defuzzify): 206.25 C
Media de los maximos (maximum-defuzzify): 230.0 C
```

## Comparación

| Método | Cálculo manual | FuzzyCLIPS |
|---|---|---|
| Media de los máximos | 230 °C | 230.0 °C |
| Centro de gravedad | 206.25 °C | 206.25 °C |

Los resultados de FuzzyCLIPS coinciden con los cálculos manuales.

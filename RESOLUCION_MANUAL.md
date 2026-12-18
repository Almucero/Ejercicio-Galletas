# Resolución manual — Galletas de la abuela María

Control difuso del horno. Índice cromático de entrada: **x = 6**.

## 1. Conjuntos difusos

### Entrada — índice cromático (0 = cruda, 10 = chamuscada)

| Conjunto | Puntos (μ/x) |
|---|---|
| un poco crudas | 1/0, 1/4, 0.5/6, 0/7 |
| medio hechas | 0/3, 1/5, 1/6, 0/8 |
| doraditas | 0/5, 1/7, 1/10 |

### Salida — temperatura del horno (°C)

| Conjunto | Puntos (μ/x) |
|---|---|
| baja | 0/150, 1/160, 1/180, 0/190 |
| media | 0/170, 1/190, 1/210, 0/230 |
| alta | 0/210, 1/220, 1/240, 0/250 |

Las gráficas están en `graficas/pertenencia_indice_cromatico.png` y `graficas/pertenencia_temperatura.png`.

## 2. Base de reglas

| Regla | Antecedente | Consecuente |
|---|---|---|
| a | un poco crudas | temperatura media |
| b | medio hechas | temperatura alta |
| c | doraditas | temperatura baja |

## 3. Difusificación (x = 6)

- **un poco crudas**: el enunciado da explícitamente **0.5/6** → μ = **0.5**
- **medio hechas**: el enunciado da explícitamente **1/6** → μ = **1.0**
- **doraditas**: entre 5 (μ=0) y 7 (μ=1) → interpolación lineal:

```
μ_doraditas(6) = (6 - 5) / (7 - 5) = 1/2 = 0.5
```

| Conjunto | μ(6) |
|---|---|
| un poco crudas | 0.5 |
| medio hechas | 1.0 |
| doraditas | 0.5 |

## 4. Inferencia (método mínimo / Mamdani)

El grado de activación de cada regla recorta el conjunto de salida:

| Regla | α | Conjunto de salida recortado |
|---|---|---|
| a | 0.5 | media ∩ 0.5 |
| b | 1.0 | alta ∩ 1.0 = alta completa |
| c | 0.5 | baja ∩ 0.5 |

Puntos de los recortes:

- **baja ∩ 0.5**: (150,0), (155,0.5), (185,0.5), (190,0)
- **media ∩ 0.5**: (170,0), (180,0.5), (220,0.5), (230,0)
- **alta ∩ 1.0**: (210,0), (220,1), (240,1), (250,0)

## 5. Agregación (máximo)

```
μ_agg(T) = max( baja∩0.5 , media∩0.5 , alta∩1.0 )
```

El máximo de la agregación es **1.0**, alcanzado en el tramo plano de *alta*: **[220, 240] °C**.

Véase `graficas/agregacion_desdifusificacion.png`.

## 6. Desdifusificación

### 6.1 Media de los máximos (MOM)

```
MOM = (220 + 240) / 2 = 230 °C
```

### 6.2 Centro de gravedad (COG)

```
COG = ∫ T · μ_agg(T) dT  /  ∫ μ_agg(T) dT
```

Forma de μ_agg(T) por tramos (máximo de los tres recortes):

| Intervalo (°C) | μ_agg(T) |
|---|---|
| 150 → 155 | sube de 0 a 0.5 |
| 155 → 215 | 0.5 |
| 215 → 220 | sube de 0.5 a 1 |
| 220 → 240 | 1 |
| 240 → 250 | baja de 1 a 0 |

Integración numérica sobre [150, 250] (paso 0.01 °C):

```
COG ≈ 206.25 °C
```

FuzzyCLIPS (`moment-defuzzify`) obtiene ≈ **206.20 °C** (misma magnitud; pequeña diferencia por discretización interna).

## 7. Resumen de resultados

| Método | Temperatura |
|---|---|
| Media de los máximos (MOM) | **230 °C** |
| Centro de gravedad (COG) | **≈ 206.25 °C** |

## 8. Correspondencia con FuzzyCLIPS

- `moment-defuzzify` → centro de gravedad  
- `maximum-defuzzify` → media de los máximos  

Código: `fuzzyclips/galletas.clp`. Salida de ejecución: `capturas/salida_fuzzyclips.txt` (y capturas de pantalla si se usa la interfaz gráfica).

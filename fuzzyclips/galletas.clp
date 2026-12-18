; Galletas de la abuela Maria - Control difuso del horno (FuzzyCLIPS)
; Indice cromatico de entrada = 6

(deftemplate indice_cromatico
  0 10
  (
    (un_poco_crudas (0 1) (4 1) (6 0.5) (7 0))
    (medio_hechas (3 0) (5 1) (6 1) (8 0))
    (doraditas (5 0) (7 1) (10 1))
  )
)

(deftemplate temperatura
  150 250
  (
    (baja (150 0) (160 1) (180 1) (190 0))
    (media (170 0) (190 1) (210 1) (230 0))
    (alta (210 0) (220 1) (240 1) (250 0))
  )
)

(deffacts hechos_iniciales
  (indice_cromatico (PI 0.01 6))
)

(defrule regla_a_crudas_media
  (indice_cromatico un_poco_crudas)
  =>
  (assert (temperatura media))
)

(defrule regla_b_medio_alta
  (indice_cromatico medio_hechas)
  =>
  (assert (temperatura alta))
)

(defrule regla_c_doraditas_baja
  (indice_cromatico doraditas)
  =>
  (assert (temperatura baja))
)

(defrule desdifusificar_y_mostrar
  (declare (salience -1))
  ?t <- (temperatura ?)
  =>
  (bind ?cog (moment-defuzzify ?t))
  (bind ?mom (maximum-defuzzify ?t))
  (printout t crlf)
  (printout t "=== Resultados FuzzyCLIPS ===" crlf)
  (printout t "Centro de gravedad (moment-defuzzify): " ?cog " C" crlf)
  (printout t "Media de los maximos (maximum-defuzzify): " ?mom " C" crlf)
  (printout t "================================" crlf)
  (printout t "Conjunto difuso agregado (temperatura):" crlf)
  (printout t ?t crlf)
)

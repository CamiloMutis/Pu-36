# 2026-11-21 · Antena armada y diagnóstico de las uniones

## Objetivo

Medir Pu-36 armada en el mismo sitio de las pruebas anteriores y compararla con el valor a superar: el alambre de cobre solo, ≈ −50 dBm ([prueba de la mañana](../2026-11-21_alambre-de-cobre-soldado/)).

## Montaje

- Mismo equipo: portátil con Linux, adaptador TP-Link TL-WN722N, misma red de prueba (canal 1).
- 8 escaneos por configuración con `herramientas/medir.py`.
- El alambre de cobre no se pudo soldar al parche: el estaño no agarraba en la lámina sin fundente.

## Resultados

| # | Configuración | Señal promedio | dBm aprox. | Redes (1.er escaneo) |
|---|---|---|---|---|
| 1 | `armada_cobre_en_corto`: armada, primera medición | 39,1 % | ≈ −77 | 2 |
| 2 | `armada_cobre_en_corto_apuntada`: armada, apuntada al router | 47,0 % | ≈ −72 | 4 |
| 3 | `solo_reflector_cobre_en_corto`: solo el reflector con la malla, cobre al aire | 56,9 % | ≈ −66 | 2 |
| 4 | `solo_reflector_vivo_sin_cobre`: solo el reflector, sin el alambre de cobre | 70,9 % | ≈ −57 | 15 |
| 5 | **`pu36_unida_con_cinta`: todas las uniones apretadas con cinta** | **88,6 %** (7 de 8 escaneos en 100 %) | **≥ −40** | 16 |

Datos por escaneo en [mediciones.csv](mediciones.csv).

![Señal escaneo a escaneo](../../docs/img/analisis/escaneo_a_escaneo.png)

## Diagnóstico con multímetro (modo continuidad)

Tras la medición 3, con la antena desconectada:

| Prueba | Puntas | Esperado | Resultado |
|---|---|---|---|
| Vivo | Centro del conector ↔ alambre de cobre | Pita | Pitó: el vivo está bien soldado |
| Malla | Malla ↔ reflector | Pita | **No pitó**: la malla no hacía contacto |
| Corto | Centro del conector ↔ reflector | No pita | **Pitó**: el vivo tocaba el reflector |

El alambre de cobre tocaba el reflector en el agujero de 3 mm y hacía corto entre el vivo y la tierra. Al quitarlo (medición 4) la señal subió de −66 a −57 dBm y aparecieron 13 redes más. Lo más probable es que las mediciones 1 y 2 tuvieran el mismo corto, porque dan el mismo patrón: pocas redes y señal baja.

## Conclusiones

- **El diseño funciona; lo que fallaba eran las uniones.** Con el corto eliminado y todo bien apretado, Pu-36 llegó al tope del adaptador (≥ −40 dBm), igual que la antena original y por encima del alambre solo (≈ −50).
- **El escaneo 7 de la medición 5 cayó a 9 %.** Es la misma caída que se vio el 19/11: un contacto que se mueve. La cinta no es una unión fiable; para el ensayo final hay que soldar (con fundente) o amarrar el alambre al parche.
- **Al pasar por el reflector, el alambre de cobre no puede tocar el borde del agujero.** Conviene dejarle el aislante blanco del coaxial en ese tramo.
- Cerca del router las dos antenas marcan 100 %, así que esta prueba no dice cuál capta más. Para eso hay que medir más lejos.

## Para la próxima

- Prueba de giro: 0°, 90° y 180° respecto al router.
- Distancias de 5, 10, 15 y 20 m, comparando con la antena original en el mismo punto.

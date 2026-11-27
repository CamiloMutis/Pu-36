# Análisis de resultados

Resumen de todas las pruebas hasta el 23/11/2026. Los números salen de [pruebas/resumen.csv](../pruebas/resumen.csv) y las gráficas se regeneran con `python3 herramientas/graficas.py .`

## Cómo evolucionó la señal

![Señal por configuración](img/analisis/senal_por_configuracion.png)

Todas estas mediciones se hicieron en el mismo sitio de la casa, con el mismo adaptador y la misma red de prueba.

| Etapa | dBm aprox. | Qué se aprendió |
|---|---|---|
| Cable pelado | ≈ −77 | Sin antena, el vivo solo capta muy poco |
| Antena original | ≥ −40 | Referencia comercial; satura el adaptador a esta distancia |
| Alambre de cobre soldado al vivo | ≈ −50 | El empalme conduce; un alambre de unos 3 cm ya es una antena básica (cuarto de onda ≈ 3,1 cm) |
| Antena armada, cobre en corto con el reflector | ≈ −77 a −66 | El corto anula la antena: igual o peor que el cable pelado |
| Reflector sin el alambre (corto eliminado) | ≈ −57 | Quitar el corto devuelve la señal |
| **Pu-36 con las uniones apretadas** | **≥ −40** (7 de 8 escaneos) | Le gana al alambre solo y llega al tope, como la original |

## Estabilidad

![Escaneo a escaneo](img/analisis/escaneo_a_escaneo.png)

Las caídas puntuales a 9 % aparecen solo cuando hay uniones flojas: alambre recién soldado, antena armada con el corto y Pu-36 unida con cinta. Con las uniones firmes la señal es plana.

## Redes captadas

![Redes vistas](img/analisis/redes_vistas.png)

- Con el corto la antena solo veía 2–4 redes; al quitarlo, 15–16.
- Pu-36 ve menos redes que la antena original (16 frente a 46) pero llega igual de fuerte a la red a la que apunta. Es lo esperado: la original es omnidireccional y Pu-36 es direccional.
- En la universidad (23/11) vio 24 redes distintas, entre −55 y −85 dBm ([detalle](../pruebas/2026-11-23_universidad-redes-cercanas/)).

## Conclusiones

1. **Pu-36 funciona.** Bien conectada, alcanza el tope del adaptador, igual que la antena comercial, y mejora ≈ 10 dB sobre el alambre solo.
2. **Lo crítico es la conexión, no las medidas de los discos.** Los dos problemas fueron la soldadura del parche (el estaño no agarra en la lámina sin fundente) y el alambre tocando el reflector.
3. **Falta demostrar la ganancia y la direccionalidad.** Cerca del router las dos antenas marcan 100 %, así que hay que medir más lejos y girando la antena (ver [método de prueba](metodo-de-prueba.md)).

## Limitaciones

- El adaptador no distingue señales más fuertes que −40 dBm.
- El porcentaje se pasa a dBm con la fórmula aproximada de NetworkManager (dBm ≈ % × 0,6 − 100).
- La posición exacta del portátil no se controló entre días.

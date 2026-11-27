# 2026-11-23 · Pu-36 en la universidad: redes cercanas

## Objetivo

Ver cuántas redes capta Pu-36 armada en un lugar distinto a la casa, con muchas redes alrededor.

## Montaje

- Pu-36 con las uniones apretadas con cinta, como en la medición 5 del [21/11](../2026-11-21_antena-armada-y-diagnostico/).
- Portátil con Linux y adaptador TP-Link TL-WN722N, 8 escaneos con `herramientas/medir.py`.
- No había una red de prueba propia: se registraron todas las redes visibles, **anónimas** (`red_01`, `red_02`… ordenadas por señal). No se guardan sus nombres.

## Resultados

- **Entre 23 y 27 redes por escaneo**, 24 redes distintas en total ([redes.csv](redes.csv), [escaneos.csv](escaneos.csv)).
- La más fuerte llegó a ≈ −55 dBm y la más débil a ≈ −85 dBm.
- Las 8 primeras se vieron en los 8 escaneos: la recepción fue estable.

![Redes en la universidad](../../docs/img/analisis/universidad_redes.png)

## Distancia estimada

Con el modelo de pérdida en interiores (exponente 3, con paredes) y suponiendo 15 dBm para celulares que comparten datos y 20 dBm para routers:

| Señal | Celular | Router |
|---|---|---|
| ≈ −55 dBm | ~10 m | — |
| ≈ −66 dBm | ~23 m | ~35 m |
| ≈ −72 dBm | — | ~55 m |

Es una estimación. El valor real puede ser la mitad o el doble según las paredes, la potencia de cada equipo y hacia dónde apuntaba la antena.

## Conclusiones

- Pu-36 recibe de forma estable redes a decenas de metros con paredes de por medio.
- El número de redes depende mucho del lugar y de hacia dónde apunte la antena. Como es direccional, capta mejor lo que tiene al frente y deja de lado lo demás, así que este conteo no se puede comparar con el de la casa.

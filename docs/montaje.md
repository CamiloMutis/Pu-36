# Montaje de Pu-36

El modelo 3D muestra cada paso con la pieza nueva resaltada: https://camilomutis.github.io/Pu-36/

## 1. Marcar y cortar los discos

Traza con compás sobre la lámina de cobre calibre 30 y corta con tijera:

- Reflector: radio 4,5 cm (plano, sin borde)
- Parche: radio 3,4 cm
- 2.º disco: radio 2,7 cm
- Director 1: radio 1,9 cm
- Directores 2, 3 y 4: radio 1,85 cm

Marca bien el centro de cada disco con un punzón: ahí va el agujero de la varilla.

## 2. Perforar

- Agujero central de 1/4" en todos los discos.
- Reflector: un agujero de 0,3 cm a 1 cm del centro, para el cable.
- Perfora con una broca pequeña primero y luego agranda, para que la lámina no se doble. Quita rebabas con la lima.

## 3. Preparar el cable

Desde la base blanca hacia la punta:

| Tramo | Largo | Va a |
|---|---|---|
| Cubierta | La que quede | No se toca |
| Malla | 0,3 cm, retorcida y sin hilos sueltos | Reflector |
| Aislante | 0,2 cm a la vista | Separa malla y vivo |
| Vivo | Hilitos retorcidos y estañados | Se empalma con el alambre |
| Alambre de cobre | Unos 2 cm, traslapado 2–3 mm con el vivo | Parche |

Prueba con multímetro, en modo continuidad:

- Pin central del conector → punta del alambre: **debe pitar**.
- Alambre → malla: **no debe pitar**.

## 4. Pasar el cable y soldar la malla

Mete el cable desde atrás por el agujero de 0,3 cm. Lija el reflector alrededor del agujero y suelda la malla en todo su contorno. El estaño no puede tocar el vivo ni el alambre.

## 5. Varilla y reflector

Pasa la varilla por el agujero central y aprieta una tuerca a cada lado del reflector. Por detrás deja solo lo justo para la tuerca. Si la base blanca choca con la tuerca de atrás, gira el codo hacia el otro lado.

## 6. Parche

Tuerca, parche, tuerca, a 1,1 cm del reflector medido con calibrador. Gíralo para que el alambre toque el parche a 1 cm del centro, lija ese punto y suelda.

Prueba: parche → reflector **no debe pitar**.

## 7 a 9. Discos parásitos

Cada uno va entre dos tuercas y no lleva soldadura:

| Disco | Posición desde el reflector |
|---|---|
| 2.º disco | 2,3 cm |
| Director 1 | 5,5 cm |
| Director 2 | 8,3 cm |
| Director 3 | 11,1 cm |
| Director 4 | 13,9 cm |

Revisa que todos queden planos, paralelos y centrados.

## 10. Conectar

Ver las dos versiones de conexión en [diseno.md](diseno.md#conexión).

## Así quedó

| De lado, en el trípode | Desde el frente | En la mano |
|---|---|---|
| ![Pu-36 de lado](img/fotos/pu36_lateral_tripode.jpg) | ![Pu-36 desde el frente](img/fotos/pu36_frente_tripode.jpg) | ![Pu-36 en la mano](img/fotos/pu36_en_la_mano.jpg) |

- Va montada en un trípode pequeño con soporte de celular, sujeta con una brida. Así es fácil apuntarla y girarla en las pruebas.
- Cada disco queda entre dos tuercas. El cable entra por detrás del reflector, y el frente de la antena es la punta larga de la varilla.

**Lecciones del armado:**
- En la lámina de cobre el estaño no agarra sin fundente.
- El alambre de cobre no puede tocar el borde del agujero del reflector, porque hace corto (ver el [diagnóstico](../pruebas/2026-11-21_antena-armada-y-diagnostico/)).
- Los discos delgados se doblan fácil: hay que enderezarlos antes de medir.

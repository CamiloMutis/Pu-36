# Pu-36

Antena WiFi casera direccional para 2,4 GHz, hecha con discos de lámina de cobre sobre una varilla roscada. Es una Yagi-Uda de discos: un reflector, un elemento activo (el parche) y cinco discos parásitos que concentran la señal hacia el frente.

**Modelo 3D interactivo:** https://camilomutis.github.io/Pu-36/
(versión conectada al router: https://camilomutis.github.io/Pu-36/#version-2)

| Versión 1 · adaptador USB | Versión 2 · router |
|---|---|
| ![Versión 1](docs/img/version1_adaptador.png) | ![Versión 2](docs/img/version2_router.png) |

## Así quedó

| | |
|---|---|
| ![Pu-36 de lado](docs/img/fotos/pu36_lateral_tripode.jpg) | ![Pu-36 en la mano](docs/img/fotos/pu36_en_la_mano.jpg) |

Más fotos en [docs/montaje.md](docs/montaje.md#así-quedó).

## Cómo nació

Pu-36 es el proyecto del Grupo 2 para el curso de Redes (Universidad, semestre 2026-2). El encargo era construir una antena casera con materiales reciclados o de bajo costo y demostrar con mediciones que funciona.

El diseño se tomó del video de KREOSAN sobre un "cañón WiFi" casero (ver [referencias](docs/referencias.md)). De ese video salen las medidas de los discos y las distancias entre ellos.

## Propósito

1. **Construir** una antena direccional de 2,4 GHz (bandas WiFi 802.11 b/g/n) con lámina de cobre, varilla, tuercas y el cable de una antena reciclada.
2. **Medir** si capta mejor que una antena comercial. Se compara contra la antena original de un adaptador USB o de un router: misma red, mismo equipo, mismo lugar.
3. **Demostrar que es direccional**: al girarla de a 45° la señal debe cambiar mucho. Al frente debe ganar y hacia atrás debe perder.

La antena se considera funcional si apuntando al router da un RSSI más cercano a cero que la antena original, sobre todo a mayor distancia.

## Por qué se llama Pu-36

El nombre viene de Marvin el Marciano, el personaje de los Looney Tunes. En los dibujos, Marvin carga un artefacto alienígena con ese nombre, que el grupo recordaba como su pistola. La antena se parece a ese arma de caricatura: un tubo con discos que "dispara" la señal en una sola dirección.

## Contenido del repositorio

```
Pu-36/
├── index.html              Modelo 3D interactivo (GitHub Pages)
├── README.md               Este archivo
├── docs/
│   ├── diseno.md           Medidas, materiales y cómo se conecta
│   ├── montaje.md          Paso a paso del armado
│   ├── metodo-de-prueba.md Protocolo de medición
│   ├── referencias.md      Fuentes del diseño
│   ├── analisis.md         Análisis de resultados con gráficas
│   └── img/                Capturas del modelo, gráficas y fotos reales
├── pruebas/
│   ├── README.md           Cómo registrar una prueba
│   ├── plantilla_mediciones.csv
│   ├── resumen.csv         Promedios de todas las configuraciones
│   ├── 2026-11-19_cable-pelado-vs-antena-original/
│   ├── 2026-11-21_alambre-de-cobre-soldado/
│   ├── 2026-11-21_antena-armada-y-diagnostico/
│   └── 2026-11-23_universidad-redes-cercanas/
└── herramientas/
    ├── medir.py            Script para medir la señal con un adaptador USB (Linux)
    └── graficas.py         Genera las gráficas del análisis
```

## Estado

| Etapa | Estado |
|---|---|
| Diseño y medidas | Listo, comparado con el plano del video |
| Modelo 3D | Listo, con montaje paso a paso y dos versiones de conexión |
| Cable de alimentación | Pelado, alargado con alambre de cobre y medido el 21/11/2026 |
| Corte de discos | Listo |
| Montaje | Armada; uniones apretadas con cinta, falta soldar el parche con fundente |
| Prueba de referencia (cable pelado contra antena original) | Hecha el 19/11/2026 |
| Prueba de la antena armada | Hecha el 21/11/2026: ≥ −40 dBm, tope del adaptador ([análisis](docs/analisis.md)) |
| Prueba en la universidad | Hecha el 23/11/2026: 23–27 redes por escaneo |
| Pruebas de distancia y direccionalidad | Pendientes |

## Resultados

![Señal por configuración](docs/img/analisis/senal_por_configuracion.png)

Bien conectada, Pu-36 llegó al tope del adaptador (≥ −40 dBm), igual que la antena original y unos 10 dB por encima del alambre de cobre solo. El detalle y las demás gráficas están en [docs/analisis.md](docs/analisis.md).


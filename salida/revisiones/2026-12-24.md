# Revisión 2026-12-24 · En Números Rojos (ritual del jueves en la nube)

## Detectado
- Métricas API del 24-12 (`salida/metricas/2026-12-24/api.json`). Publicados en los últimos 7 días (vistas totales; % visto y subs de `porVideo28`):

| Fecha | Video | Vistas | % visto | Subs |
|---|---|---|---|---|
| 17-12 | Perú casi alcanza a Chile en tamaño. ¿Quién vive mejor? (largo) | 124 | 44,2 | 0 |
| 18-12 | Las reservas de Bolivia cayeron 87 %. Las de Perú subieron (Short) | 328 | 57,4 | 0 |
| 19-12 | Perú produce más. Bolivia tenía menos pobreza en 2024 (Short) | 1.022 | 51,0 | 0 |
| 20-12 | Perú dejó de pagar y Colombia no. Hoy casi empatan (tráiler) | 1.053 | 76,2 | 1 |
| 20-12 | Perú dejó de pagar su deuda y Colombia no. ¿Quién ganó? (largo) | 68 | 44,2 | 0 |
| 21-12 | México se ató a EE. UU. y Perú no. ¿Quién ganó? (Short) | 156 | 78,0 | 0 |
| 22-12 | Bolivia fijó el dólar y Paraguay no. ¿Y los precios? (Short) | 223 | s/d | s/d |
| 23-12 | Desde 2000, Perú creció casi el doble que Ecuador (Short) | 295 | s/d | s/d |
| 24-12 | México duplicó su sueldo mínimo. ¿Y Perú? (tráiler, horas) | 20 | s/d | s/d |

- Mejor Short: el tráiler Perú–Colombia (1.053, 76 % visto): pareja andina con Perú y una decisión clara. Peor: México–Perú crecimiento (156): buena retención (78 %), pero el feed casi no lo repartió.
- **Los dos últimos largos del molde no arrancaron:** Perú–Chile 124 vistas a 7 días y Perú–Colombia 68 a 4 días, contra 72 K (Ecuador–Perú) y 17 K (Bolivia gas). En los dos virales el OTRO país toma la decisión dramática (dolarizar, nacionalizar) y Perú es el "no"; en los dos flojos la decisión es de Perú o no hay decisión. Son 2 piezas, una aún joven: se anota como hipótesis, no se cambia el patrón (el largo del jue 31 tiene a Perú como el que firma; se medirá contra esto).
- YPP: 131 subs / 1.000; 4.113 h de largos en 365 días (aprox.; las oficiales solo cuentan videos públicos).
- Red de esta sesión: sin api.worldbank.org, sin commons.wikimedia.org y sin el servicio de voz (speech.platform.bing.com). Datos del caché WDI; hechos por WebSearch; fotos con `busqueda` (las resuelve la nube).

## Mejorado
- Simulador de ritmo con voz estimada (herramienta temporal, no commiteada): escribe sidecars de voz a K s por palabra hablada y corre `preparar-tesis` con fotos supuestas. Calibrado con los 3 largos de diciembre (0,335 s/palabra: 10:29 vs 10:20 real, 11:23 vs 11:43, 10:31 vs 10:51). Cada largo se probó en 0,32 / 0,335 / 0,35.
- Los revisores frenaron 9 errores de verdad: "Ecuador no firmó" (sí firmó un acuerdo recíproco el 13-03-2026, no vigente: el título pasó a "Perú tiene TLC…"); "dos días después" (fue al día siguiente, 16-05-2006); el dictamen de la Corte Constitucional de diciembre; Brasil adelante ya en 2020; "Perú vive más en años normales" (falso en 1990–98 y 2008–13); el DU 017-2019 "afilió a todos" (abrió la afiliación); PPA 2025 contra dólares corrientes 2023; "en 2021 perdió cinco años" (fue 2019–2021); "Ecuador exportaba más" (solo en proporción).

## Herramientas exploradas
- Pedido de carátula por el canal de Entender Chile con el título cambiado a mitad del ritual: el texto de la imagen (etiquetas y pregunta) no depende del título, así que el pedido sirve igual.

## Agregado
- `contenido/semana/2026-12-31-1900-tesis-peru-ecuador-tlc.json` (largo aprobado) y `contenido/semana/2026-12-30-1300-grafico-peru-ecuador-inversion-trailer.json` (anticipo aprobado). También en `contenido/guiones/`.
- `contenido/reserva/`: Brasil–Perú salud (largo, r2 4,13 con B2; cambios de r2 aplicados), sus dos anticipos (r2 4,0 con B7; uno nuevo sin revisar) y el anticipo Perú–Ecuador v1 (r2 4,14 con B7).
- `contenido/verificaciones/peru-ecuador-tlc.md` y `brasil-peru-salud.md`.
- Pedidos de carátula en `entender-chile/contenido/urgente/` (Perú–Ecuador y Brasil–Perú).

## Pendiente
- **Carátula del jue 31:** no llegó durante el ritual. Cuando aparezca `entender-chile/contenido/caratulas/externos/numeros-rojos/2026-12-31-peru-ecuador-tlc.png`, revisarla (skill `caratula`), copiarla a `contenido/caratulas/2026-12-31-1900-tesis-peru-ecuador-tlc.png` y commitear: sin ella el largo no se sube.
- Dom 03-01 y vie 01-01 vacías. Brasil–Perú necesita una ronda nueva (pieza en reserva con los cambios ya aplicados) para otra semana; el pedido de carátula de Brasil queda hecho para cuando salga.
- Si el acuerdo Ecuador–EE. UU. cambia de estado antes del 31-12, ajustar la escena c4e6 del largo antes de que se suba.
- El próximo largo real (jue 07-01) aún no tiene tema: cuando se fije, conviene que el pedido de suscripción lo nombre.

## Cumplimiento
- Ideas distintas a lo publicado: TLC Perú–EE. UU. frente a Ecuador (comercio e inversión) es tema nuevo; ningún tema pasa de 3 piezas (Ecuador–Perú inflación no se tocó).
- Narrativa propia: el largo abre con la escena de Washington del 12-04-2006, tiene giro por capítulo (el que no firmó exporta igual en proporción; Ecuador gana en pobreza con la línea alta, desempleo e inflación) y remate espejo.
- Fuente nombrada en la voz y enlazada en la descripción (WDI CC BY 4.0, DS 009-2009-MINCETUR, USTR, prensa fechada). Fotos de Commons con crédito.
- Título que cumple: "Perú tiene TLC con EE. UU. y Ecuador no" es exacto hoy (el acuerdo ecuatoriano de 2026 no es TLC ni rige, y el video lo cuenta).
- Largo ≥ 8 min (9:37–10:25 estimado) con capítulos; texto 100 % nuevo; anticipo con texto y empaque nuevos (dos intentos cayeron por B7: el revisor lo exige).
- Sin consejo financiero ni de inversión. Voz sintetizada dicha en la descripción. Sin imagen realista de escena real ni voz clonada: no corresponde la casilla de contenido alterado.

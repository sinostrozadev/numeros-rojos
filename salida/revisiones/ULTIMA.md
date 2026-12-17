# Revisión 2026-12-17 · En Números Rojos (ritual del jueves en la nube)

## Detectado
- Métricas API del 17-12 (16:06 UTC). Publicados en los últimos 7 días:

| Fecha | Video | Vistas | % visto (28 d) | Subs (28 d) |
|---|---|---|---|---|
| 11-12 | Bolivia era más rica que Vietnam. ¿Qué pasó? (Short) | 698 | 38,6 | 2 |
| 12-12 | Brasil era más rico que Dominicana. ¿Qué pasó? (Short) | 80 | 81,0 | 0 |
| 13-12 | Costa Rica era más pobre que México. ¿Qué pasó? (Short) | 207 | 44,0 | 0 |
| 14-12 | ¿Dónde suben menos los precios: en Perú o en Ecuador? (Short) | 98 | 47,0 | 0 |
| 15-12 | Perú y Bolivia partieron iguales. Luego, rumbos opuestos (tráiler) | 1.104 | s/d | s/d |
| 15-12 | **Bolivia nacionalizó el gas y Perú no. ¿Quién ganó?** (largo) | **6.273** en 2 días | s/d | s/d |
| 16-12 | Perú tiene banco central autónomo. ¿Se nota en los precios? (Short) | 268 | s/d | s/d |

- Mejor Short: el tráiler Perú–Bolivia (1.104), porque empuja a un largo del molde con Perú dentro. Peor: Brasil–Dominicana (80): alta retención pero sin público grande ni Perú.
- El viral Ecuador–Perú `hRv0THGMPk4` va en 70,4 K vistas; Bolivia–gas confirma el patrón (2.º largo del molde con Perú: 6,3 K en 2 días). YPP: 106 subs / 1.000; 2.758 h / 4.000.
- **Ojo semana en curso (no es de este ritual):** en el api.json de las 16:06 UTC, `BYvpBTIjuCQ` (plan: jue 17 13:00) seguía privado con publishAt 20-12 16:00, el mismo de `x3uu8pvszYU`; y `HjK40z0q9Us` (plan: dom 20 19:00) está privado sin fecha como "(versión anterior)", así que el dom 20 19:00 no tiene largo programado. El bloque JSON del plan todavía dice "programado".
- Red de esta sesión: api.worldbank.org, commons.wikimedia.org y sitios oficiales bloqueados por curl/WebFetch. Se trabajó con el caché WDI/Maddison del repo y con WebSearch para los hechos. Las fotos van con `busqueda` (las resuelve la nube).

## Mejorado
- Semana 21→27 escrita y revisada: 6 piezas aprobadas por revisores independientes Opus (subagente nuevo por ronda), 3 ranuras vacías.
- Los revisores frenaron 5 errores de verdad antes de producir: el 84 % de México era solo no petrolero y de ene–oct; el "dólar quieto" de Bolivia era solo el oficial; "Brasil no" bajó aranceles / no abrió su comercio (falso dos veces); el Plan Brady "se notaba" en una línea que subía; y el tramo 2013–2020 de Venezuela mezclaba la pandemia con las sanciones.
- Neutralidad: el largo de Venezuela carga también el costo del ajuste peruano (pobreza 1985-86 → 1991 con la hiperinflación en medio), la bonanza minera de Perú y el petróleo de 1991; corta antes de la pandemia.

## Herramientas exploradas
- WITS (Banco Mundial) como fuente de aranceles aceptada por el validador: la OMC no está en la lista `OFICIAL` de `scripts/verificar-cifras.mts` y no se agregó (pide licencia verificada).

## Agregado
- `contenido/semana/`: 6 guiones con nombre de ranura (la nube los sube). `contenido/verificaciones/`: informe de verificación y salida de validadores de cada pieza.
- `contenido/reserva/`: Perú–Brasil (r3 3,86), México–Brasil (r1 3,71), Ecuador–Colombia (sin revisar, tema dólar gastado), tráiler v1 de Venezuela (r2 con bloqueantes).
- Carátulas GPT pedidas a Entender Chile (molde dos mapas + ¿QUIÉN GANÓ?).

## Pendiente
- Si la carátula de Perú–Colombia no llegó durante el ritual, copiarla de `entender-chile/contenido/caratulas/externos/numeros-rojos/2026-12-24-peru-colombia-deuda.png` a `contenido/caratulas/2026-12-24-1900-tesis-peru-colombia-deuda.png` y commitear (semana.yml la espera).
- Revisar la semana en curso: Short de Ecuador del jue 17 y largo del dom 20 19:00 (ver Detectado).
- Mié 23, vie 25 y sáb 26 quedan vacías. No hay plan B aprobado; Perú–Brasil se arregla solo con título y descripción ("Perú casi eliminó sus aranceles y Brasil no"), pero necesita una ronda nueva como pieza nueva.

## Cumplimiento
- Ideas distintas a todo lo publicado: pares nuevos (México–Perú, Bolivia–Paraguay, Perú–Colombia, Venezuela–Perú); ningún tema pasa de 3 piezas.
- Narrativa propia (gancho → desarrollo → giro), fuente nombrada en la voz y enlazada en la descripción; datos WDI y Maddison (CC BY 4.0) y oficiales a mano; sin FMI, OCDE, Numbeo ni Banco Central de Chile.
- Largos de 1.478 y 1.640 palabras (≥ 8 min), con capítulos, escena de arranque y texto 100 % nuevo; tráileres con texto nuevo respecto de su largo (B7 comprobado por los revisores).
- Tanda: ganchos distintos; gráficos de líneas, barras, años, iconos y mapas; descripciones distintas. Sin consejo financiero; "Voz sintetizada" en cada descripción; sin imagen realista ni voz clonada (casilla de contenido alterado: no).

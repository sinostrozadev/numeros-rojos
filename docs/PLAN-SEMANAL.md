# En Números Rojos — Plan semanal (rodante)

> **Desde 2026-12-17: lo que está en `contenido/semana/` lo sube SOLO la nube (GitHub Actions). Las sesiones locales no lo suben por Studio.** Lo aprobado se programa en el acto, con plan B fechado (ver `CLAUDE.md`).


> **2026-11-15 (agente de producción):** semana 16→22 producida y programada; ids verificados en YouTube/Studio según la tabla JSON. Revisor independiente aplicado a cada guion (veredictos en `salida/revisiones/guiones/`).

> Actualizado **2026-11-06 09:10** (America/Santiago) por Claude (agente de documentación). Método: skill global `plan-semanal`.
> **2026-11-18:** canal solo de largos desde el 23-11 (ver hito del jue 19-11 abajo). **REVERTIDO el 25-11: vuelve el Short diario 13:00 (hito del jue 26-11, arriba).**
> Regla: siempre hay plan de la semana en curso **y** de la siguiente. Cuando a la semana en curso le quedan < 3 ranuras futuras
> con guion, o termina, se hace el ritual de cierre y se arma la que viene. **Manda el bloque JSON del final** (lo leen
> `estado.mts` y el panel de Santiago); la tabla es su vista legible.

## 🔒 Semana 2027-01-04 (lun) → 2027-01-10 (dom) · ritual en la nube jue 2026-12-31

> Escrita y verificada en la nube (WebSearch; WDI en caché; electricidad desde el CSV oficial de OWID energy-data en GitHub, origen Ember CC BY 4.0, años desde 2000; sin red a api.worldbank.org, Commons ni al servicio de voz). Revisor independiente Opus, un subagente nuevo por ronda; veredictos en `salida/revisiones/guiones/`.
> **Ritmo de los largos probado con voz ESTIMADA** (0,32 / 0,335 / 0,35 s por palabra) y **con todas las fotos fallando** (lo más estricto: si Commons falla en la nube, el ritmo aguanta). La voz real la sintetiza la nube.
> "¿Quién ganó?": ninguna pieza programada lo lleva (el único era el largo del jue 07, que no salió).
> **Ranura vacía antes que guion malo:** el largo Chile–Perú (Codelco) no pasó en 3 rondas (3,75 / 4,13 / 3,88, la última con Verdad 3: propiedad de las minas en los 60, rótulo de "cobre nuevo", brecha absoluta vs. relativa, "sin cobre caro" en 2021–2025). Va a `contenido/reserva/` con los cambios de la ronda 3 por aplicar. Su anticipo (aprobado r2 4,14) no sale porque dice "mañana". El jue 07 19:00 y el mié 06 13:00 quedan vacíos. Su carátula GPT ya existe (`entender-chile: contenido/caratulas/externos/numeros-rojos/2027-01-07-chile-peru-codelco.png`) por si se rehace.
> **Plan B:** no hay pieza de reserva aprobada y autónoma. Si el largo del dom 10 falla en la nube, desprogramar su anticipo del vie 08 (`"desprogramar"` en su registro de `salida/subidas/`): su voz dice "el domingo".
> **Carátula del dom 10:** GPT, llegó en el ritual y está en `contenido/caratulas/2027-01-10-1900-tesis-ecuador-peru-luz.png` (1280×720, 1,27 MB, IEND verificado).

| Día | Hora | Formato | Pieza | Revisor | Estado |
|---|---|---|---|---|---|
| lun 04-01 | 13:00 | Short DATO | Perú tiene Machu Picchu y Dominicana, los turistas | r1 4,14 | en contenido/semana, sube la nube · `contenido/semana/2027-01-04-1300-grafico-peru-dominicana-turismo.json` |
| mié 06-01 | 13:00 | Short ANTICIPO | (vacía: su largo no aprobó; anticipo en `contenido/reserva/grafico-chile-peru-codelco-trailer.json`) | r2 4,14 | vacía |
| jue 07-01 | 19:00 | largo | (vacía) Chile guardó Codelco y Perú vendió sus minas. ¿Quién ganó? | r1 3,75 · r2 4,13 · r3 3,88 | vacía · `contenido/reserva/tesis-chile-peru-codelco.json` |
| vie 08-01 | 13:00 | Short ANTICIPO | Ecuador dependía de sus represas y se quedó a oscuras | r3 4,14 | en contenido/semana, sube la nube · `contenido/semana/2027-01-08-1300-grafico-ecuador-peru-luz-trailer.json` |
| dom 10-01 | 19:00 | largo | **Ecuador apostó al agua. Perú sumó gas. ¿Quién quedó sin luz?** (carátula GPT) | r2 4,38 | en contenido/semana, sube la nube · `contenido/semana/2027-01-10-1900-tesis-ecuador-peru-luz.json` |

## 🔒 Semana 2026-12-28 (lun) → 2027-01-03 (dom) · ritual en la nube jue 2026-12-24

> Escrita y verificada en la nube (WebSearch; WDI en caché, sin red a api.worldbank.org, Commons ni al servicio de voz). Revisor independiente Opus, un subagente nuevo por ronda; veredictos en `salida/revisiones/guiones/`.
> **Ritmo de los largos probado con voz ESTIMADA** (`problemasDeRitmo` con 0,32 / 0,335 / 0,35 s por palabra; 0,335 dio 10:29 para México–Perú, que real dura 10:20): sin errores en los tres. La voz real la sintetiza la nube.
> Cadencia 2026-12-22: 3 Shorts (lun, mié, vie) + 2 largos (jue, dom). "¿Quién ganó?" solo en el largo del jue (1 de 5).
> **27-12 noche (sesión local):** jue 31 reparado y programado; vie 01 y dom 03 llenados con Argentina–Perú (el dólar). Si el largo del dom 03 fallara, desprogramar su anticipo del vie 01 (dice "el domingo").
> **Ranura vacía antes que guion malo:** Brasil–Perú (salud) no pasó la 2.ª ronda (4,13 con B2) y se descarta esta semana (CRITERIOS §3): el dom 03 19:00 y su anticipo del vie 01 quedan vacíos.
> **Plan B:** no hay pieza de reserva aprobada. Si el largo del jue 31 falla en la nube, desprogramar su anticipo del mié 30 (`"desprogramar"` en su registro de `salida/subidas/`): su voz dice "mañana".
> **Carátula del jue 31:** pedida a Entender Chile (`contenido/urgente/PEDIDO-numeros-rojos-peru-ecuador-tlc.md`, salida `contenido/caratulas/externos/numeros-rojos/2026-12-31-peru-ecuador-tlc.png`). No llegó durante el ritual: copiarla a `contenido/caratulas/2026-12-31-1900-tesis-peru-ecuador-tlc.png` y commitear; `semana.yml` sube el largo en cuanto llegue.

| Día | Hora | Formato | Pieza | Revisor | Estado |
|---|---|---|---|---|---|
| lun 28-12 | 13:00 | Short DATO | Argentina le puso cepo al dólar. ¿Le fue mejor que a Perú? | (ritual 17-12) | programado `KopmjK97L9I` (publishAt 2026-12-28T16:00Z) |
| mié 30-12 | 13:00 | Short ANTICIPO | ¿Por qué Perú atrae más inversión que Ecuador? | r2 4,14 | programado `cFlmbAzBeco` · publishAt 2026-12-30T16:00Z verificado por API |
| jue 31-12 | 19:00 | largo | **Perú tiene TLC con EE. UU. y Ecuador no. ¿Quién ganó?** (carátula GPT) | r2 4,63 · r3-delta visual | programado `2jA3FGpsGuM` · publishAt 2026-12-31T22:00Z verificado por API |
| vie 01-01 | 13:00 | Short ANTICIPO | Perú agrandó su colchón de dólares. ¿Y Argentina? | r3-delta 4,14 | programado `F2BY7prG6tA` · publishAt 2027-01-01T16:00Z verificado por API |
| dom 03-01 | 19:00 | largo | **Argentina cerró el dólar y Perú lo soltó. ¿Qué pasó?** (carátula GPT) | r3 4,38 (excepción, ver DECISIONES 27-12) | programado `TrYMgrSH6Iw` · publishAt 2027-01-03T22:00Z verificado por API |

## 🔒 Semana 2026-12-21 (lun) → 2026-12-27 (dom) · ritual en la nube jue 2026-12-17

> Escrita, verificada (WebSearch; WDI/Maddison en caché) y revisada por revisores independientes Opus (un subagente nuevo por ronda; veredictos en `salida/revisiones/guiones/`). Lo aprobado está en `contenido/semana/` y lo sube la nube.
> Patrón: eje andino con Perú protagonista, molde "X hizo… y Y no. ¿Quién ganó?", pares rotados (Colombia, Venezuela, México, Bolivia–Paraguay). Se respetó el tope de 3 piezas por tema.
> **Plan B:** no hay pieza de reserva aprobada esta semana (las 4 en `contenido/reserva/` no pasaron o no se revisaron). Las ranuras vacías quedan vacías (ranura vacía antes que guion malo). Si un largo falla en la nube, su tráiler debe desprogramarse (`"desprogramar"` en su registro de `salida/subidas/`).

| Día | Hora | Formato | Pieza | Revisor | Estado |
|---|---|---|---|---|---|
| lun 21-12 | 13:00 | Short DATO | México se ató a EE. UU. y Perú no. ¿Quién ganó? | r2 4,29 | en contenido/semana, sube la nube · `contenido/semana/2026-12-21-1300-grafico-mexico-peru-crecimiento.json` |
| mar 22-12 | 13:00 | Short DATO | Bolivia fijó el dólar y Paraguay no. ¿Y los precios? | r3 4,14 | en contenido/semana, sube la nube · `contenido/semana/2026-12-22-1300-grafico-bolivia-paraguay-dolar.json` |
| mié 23-12 | 13:00 | Short DATO | Desde 2000, Perú creció casi el doble que Ecuador (movido del dom 20) | r2 4,14 | ✓ nube | `BYvpBTIjuCQ` · publishAt 2026-12-23T16:00:00Z verificado por API |
| jue 24-12 | 13:00 | Short TRÁILER | México duplicó su sueldo mínimo. ¿Y Perú? (tráiler `DmrGCoZK9M4`; el cepo KopmjK97L9I pasó al lun 28 13:00) | r3 4,33 | programado y verificado · `contenido/semana/2026-12-24-1300-grafico-mexico-peru-minimo-trailer.json` |
| jue 24-12 | 19:00 | largo | **México duplicó su sueldo mínimo y Perú no. ¿Quién ganó?** `RB32M2r7yzs` (carátula GPT v2 pedida; va con la provisional hasta que llegue) | r3 4,43 (V5) | programado y verificado · `contenido/semana/2026-12-24-1900-tesis-mexico-peru-minimo.json` |
| vie 25-12 | 13:00 | Short DATO | Paraguay cobra 10 % a las empresas. Perú, casi el triple | r2 4,14 | en contenido/semana, sube la nube · `contenido/semana/2026-12-25-1300-grafico-paraguay-peru-impuestos.json` |
| sáb 26-12 | 13:00 | Short DATO | Costa Rica no tiene ejército. ¿Vive mejor que Perú? | r2 4,0 | en contenido/semana, sube la nube · `contenido/semana/2026-12-26-1300-grafico-costa-rica-peru-ejercito.json` |
| dom 27-12 | 13:00 | Short TRÁILER | Perú pasó a Venezuela en 2017. ¿Fueron los precios? | r1 4,29 | en contenido/semana, sube la nube · `contenido/semana/2026-12-27-1300-grafico-venezuela-peru-trailer-v2.json` |
| dom 27-12 | 19:00 | largo | **Venezuela controló precios y Perú los liberó. ¿Quién ganó?** (carátula GPT `contenido/caratulas/2026-12-27-1900-tesis-venezuela-peru-precios-v2.png`) | r2 4,57 | en contenido/semana, sube la nube · `contenido/semana/2026-12-27-1900-tesis-venezuela-peru-precios-v2.json` |

## 🔒 Semana 2026-12-14 (lun) → 2026-12-20 (dom) · producida dom 13 → lun 14 tras el viral de Ecuador–Perú

> **Pausa anulada:** `hRv0THGMPk4` (Ecuador–Perú) llegó a 43 K vistas en 3 días (Perú 77 %, Browse 84,6 %). Detalle en `docs/DECISIONES.md` 2026-12-13.
> Eje andino con Perú protagonista; título "X hizo… y Y… ¿Quién ganó?"; carátula dos mapas. Revisor independiente con máximo 2 rondas; render en la nube.
> Related video: Shorts de lun y mar → hRv0THGMPk4; los de Bolivia → 3AvxhLm01zQ y el tráiler de Chile → HjK40z0q9Us, que se ponen tras cada estreno (`salida/tmp/tras-estreno.sh`).

| Día | Hora | Formato | Pieza | Revisor | Render | Video |
|---|---|---|---|---|---|---|
| lun 14-12 | 13:00 | Short DATO (derivado del viral) | ¿Dónde suben menos los precios: en Perú o en Ecuador? | r2 4,0 | ✓ nube | `k5B0LfgnuuA` · publishAt 2026-12-14T16:00:00Z verificado por API |
| mar 15-12 | 13:00 | Short TRÁILER (adelantado el 15-12) | Perú y Bolivia partieron iguales. Luego, rumbos opuestos | r2 4,14 | ✓ nube | `GHKEowWs0_A` · publishAt 2026-12-15T16:00:00Z verificado por API (dice "video largo de hoy": cuadra) |
| mar 15-12 | 19:00 | largo (adelantado el 15-12, orden de Santiago) | **Bolivia nacionalizó el gas y Perú no. ¿Quién ganó?** (con Camisea en el cap. 2; carátula GPT `salida/caratulas/bolivia-gas.png`) | r2 4,43 (V5) | ✓ nube | `3zvq8JBgSpM` · publishAt 2026-12-15T22:00:00Z, processed, 11:36, verificado por API (la versión sin Camisea `3AvxhLm01zQ` quedó privada sin fecha "(versión anterior)") |
| mié 16-12 | 13:00 | Short DATO (pedido del público) | Perú tiene banco central autónomo. ¿Se nota en los precios? | r2 4,14 | ✓ nube | `l-0E0wkMBd0` · publishAt 2026-12-16T16:00:00Z verificado por API; related→hRv0THGMPk4 |
| jue 17-12 | 13:00 | Short DATO | (sin pieza: x3uu8pvszYU no alcanzó a moverse antes de la caída de WSL) | — | — | BYvpBTIjuCQ → mié 23-12 13:00 |
| jue 17-12 | 19:00 | largo | **Perú casi alcanza a Chile en tamaño. ¿Quién vive mejor?** (carátula GPT `salida/caratulas/peru-chile-alcanza.png`, puesta el 18-12) | r3 4,43 (V5) | ✓ nube (run 49537545271) | `OeKE1atx34Y` · publicado 2026-12-17T22:00Z |
| vie 18-12 | 13:00 | Short DATO | Las reservas de Bolivia cayeron 87 %. Las de Perú subieron | r2 4,29 | ✓ nube | `-YjLB2KgTIY` · publishAt 2026-12-18T16:00:00Z verificado (reemplazo; el viejo wQ82W0qI01w quedó privado sin fecha "(versión anterior)") |
| sáb 19-12 | 13:00 | Short DATO | Perú produce más. Bolivia tenía menos pobreza en 2024 | r2 4,29 | ✓ nube | `XMkdjtQvwyw` · publishAt 2026-12-19T16:00:00Z verificado por API |
| dom 20-12 | 13:00 | Short TRÁILER | Perú dejó de pagar y Colombia no. Hoy casi empatan (tráiler Perú–Colombia, movido del jue 24) | r2 | ✓ nube | `NnBAOtzbA6g` · publishAt 2026-12-20T16:00:00Z verificado por API (x3uu8pvszYU quedó privado sin fecha: su voz dice "de hoy") |
| dom 20-12 | 19:00 | largo | **Perú dejó de pagar su deuda y Colombia no. ¿Quién ganó?** (adelantado del jue 24; carátula provisional del render hasta que llegue la GPT) | r2 4,43 | render+subida en la nube | `contenido/semana/2026-12-20-1900-tesis-peru-colombia-deuda.json` · HjK40z0q9Us retirado (privado "(versión anterior)": lo reemplazó OeKE1atx34Y el jue 17) |

## 🔒 Semana 2026-12-07 (lun) → 2026-12-13 (dom) · producida el lun 07-12 de madrugada (el ritual del jue 03 no corrió)

> **Corte del 07-12: no se cumple ningún criterio** (detalle en `docs/DECISIONES.md` 2026-12-07). Haití: 703 impresiones, CTR 2,1 %, 27 vistas.
> **Decisión pendiente de Santiago:** pausar NR y pasar el cupo a Línea Punteada (propuesta por regla de ESTRATEGIA §0). Hasta que decida,
> la semana sale tal cual. Todos los guiones: verificar-cifras + --revisar + revisor independiente Opus; render en GitHub Actions.

| Día | Hora | Formato | Pieza | Revisor | Render | Video |
|---|---|---|---|---|---|---|
| lun 07-12 | 13:00 | Short TRÁILER | Paraguay crece más rápido que Uruguay. Y queda más lejos | r1 4,29 → cambios aplicados | ✓ nube | `7En5VDCaipY` · publishAt 2026-12-07T16:00:00Z verificado por API |
| lun 07-12 | 19:00 | largo | ¿Por qué Uruguay se hizo rico y Paraguay no? (carátula GPT `salida/caratulas/uruguay-paraguay.png`) | r3 4,43 con cambio aplicado | ✓ nube | `1z-GqyVu2-0` · publishAt 2026-12-07T22:00:00Z (Studio lo dejó sin fecha → puesto por API) verificado por API |
| mar 08-12 | 13:00 | Short DATO | Un guyanés producía menos que medio chileno. Hoy, 2,7 veces | r1 4,43 → ≈4,6 con cambios | ✓ nube | `BCjyOnKk1kA` · publishAt 2026-12-08T16:00:00Z verificado por API |
| mié 09-12 | 13:00 | Short DATO | México era más rico que Polonia. ¿Qué pasó? | r1 4,0 → 4,29 con cambios (re-render: rótulo) | ✓ nube | `UQhBXRJ6xFo` · publishAt 2026-12-09T16:00:00Z verificado por API |
| jue 10-12 | 13:00 | Short TRÁILER | Ecuador usa el dólar y Perú no. Su inflación, casi igual | r1 3,86 → ≈4,1 con cambios | ✓ nube | `PLp9KjKuZ88` · publishAt 2026-12-10T16:00:00Z verificado por API |
| jue 10-12 | 19:00 | largo | **Ecuador adoptó el dólar y Perú no. ¿Quién ganó?** (molde Haití; carátula GPT `salida/caratulas/ecuador-peru.png`) | r1 4,29 → ≈4,6 con cambios | ✓ nube | `hRv0THGMPk4` · publishAt 2026-12-10T22:00:00Z (puesto por API) verificado por API |
| vie 11-12 | 13:00 | Short DATO | Bolivia era más rica que Vietnam. ¿Qué pasó? | r1 4,14 → 4,43 con cambios | ✓ nube | `AjsFHND-spM` · publishAt 2026-12-11T16:00:00Z verificado por API |
| sáb 12-12 | 13:00 | Short DATO | Brasil era más rico que Dominicana. ¿Qué pasó? | r1 3,86 → 4,14 con cambios (re-render: etiqueta) | ✓ nube | `n7YcWwqupvY` · publishAt 2026-12-12T16:00:00Z verificado por API |
| dom 13-12 | 13:00 | Short DATO | Costa Rica era más pobre que México. ¿Qué pasó? | r1 3,86 → 4,14 con cambios (re-render: rótulo) | ✓ nube | `Y0YuFr1AWwo` · publishAt 2026-12-13T16:00:00Z verificado por API |


## 🔒 Hito del jue 2026-11-26 17:00 → semana 2026-11-30 (lun) → 2026-12-06 (dom) · preparado el 25-11 noche

> **2026-11-25: VUELVE EL SHORT DIARIO** (orden de Santiago: "todos los canales deben tener shorts para los suscriptores y largos para
> las horas"; `docs/ESTRATEGIA.md` §000). Semana tipo = **2 largos (lun y jue 19:00) + 7 Shorts (13:00)**: los días de largo el Short es
> su **TRÁILER** (`generar-guiones --derivar-de <largo> --tema "…"`, cierre que remite al largo, related video → largo; `GUION.md` §4c-A);
> los otros 5 días, **Short de DATO** de comparación entre países (gancho §4b, fórmula directa de LP, §4c-B). Nunca temas solo-Chile.
> Todo guion: `verificar-cifras` + `--revisar` + revisor independiente (promedio ≥ 4, ningún criterio < 3) antes de renderizar.

**Semana en curso 23→29 (Shorts agregados el 25-11):**

| Día | Hora | Formato | Título | Estado | Video |
|---|---|---|---|---|---|
| jue 26-11 | 13:00 | Short TRÁILER | Chile se acercó a Nueva Zelanda en 1928. ¿Qué pasó? | programado (publishAt 13:00 verificado por API) | `K1y43ptjkvs` |
| jue 26-11 | 19:00 | largo | ¿Por qué Nueva Zelanda se hizo rica y Chile no? | programado | `n8fV62smf04` |
| vie 27-11 | 13:00 | Short DATO | Un chileno vive más que un estadounidense. ¿Cómo? | programado (publishAt 13:00 verificado por API) | `AuMaUJ9CHy4` |
| sáb 28-11 | 13:00 | Short DATO | Argentina le sacaba 55 % a Chile en 1990. Hoy va detrás | programado (publishAt 13:00 verificado por API) | `_BbvmhwQ_9g` |
| dom 29-11 | 13:00 | Short DATO | Perú tuvo más de 7.000 % de inflación. Hoy, menos que Chile | programado (publishAt 13:00 verificado por API) | `FQp6ZZQJ-M0` |

**Cierre de la semana 23→29 (ritual del jue 26-11, terminado el vie 27-11 madrugada):** Irlanda (lun 23) y Nueva Zelanda
`n8fV62smf04` (jue 26) publicados; Shorts 27/28/29 programados y verificados. Métricas 26-11: 7 subs · 3.805 vistas (2.959 de Shorts).
Nueva Zelanda se mide a 7 días (CTR, impresiones, 30 s) en el control del lun 30-11.

Lun 30-11: Haití no salió (Santiago lo vio el 30-11: "muy bueno", pidió un mínimo de permanencia por imagen) → pasa al **sáb 05-12** (tráiler 11:00, largo 19:00); el respaldo Uruguay–Paraguay sigue en reserva.

**Semana 30-11 → 06-12 — ASEGURADA (guiones con revisor independiente; renders en la nube; Shorts programados y verificados por API):**

| Día | Hora | Formato | Pieza | Revisor | Render | Estado / video |
|---|---|---|---|---|---|---|
| mar 01-12 | 13:00 | Short DATO | Argentina producía más que Uruguay. Desde 2014, al revés | ✓ 4,14 | ✓ nube | programado `3vTK9EZLDlY` |
| mié 02-12 | 13:00 | Short DATO | Un puertorriqueño produce más que un panameño. Y son menos | ✓ r2 4,29 | ✓ nube | programado `DzmImUcyySs` |
| jue 03-12 | 13:00 | Short TRÁILER | En 2024, Argentina 208 % y Perú 5 %. En 1990, al revés | ✓ r2 4,14 | ✓ nube | programado `Lhk4vEHPttE` |
| jue 03-12 | 19:00 | largo | **Perú tuvo peor inflación que Argentina. ¿Qué pasó?** (carátula GPT `salida/caratulas/peru-argentina.png`, revisada) | ✓ r2 4,43 | ✓ nube | programado `GPI5h-uw66M` (carátula GPT cargada; Studio lo dejó sin fecha → publishAt puesto por API) |
| vie 04-12 | 13:00 | Short DATO | Singapur y Chile iban casi parejos en 1960. ¿Qué pasó? | ✓ 4,29 | ✓ nube | programado `aLEBv-UO1JE` (Studio lo dejó sin fecha; publishAt puesto por API) |
| sáb 05-12 | 11:00 | Short TRÁILER | En 1954, Haití era más rico que su vecino. ¿Qué pasó? (tráiler de Haití, sin fotos: no necesitó re-render) | (filtros del 26-11) | ✓ nube | programado `EPyqg1wKfSc` (publishAt verificado por API) |
| sáb 05-12 | 13:00 | Short DATO | Portugal producía 2,5 veces lo de Chile. Hoy, 1,4 | ✓ r2 4,29 | ✓ nube (re-render: Chile dorado en todo) | programado `zWQmrZk0pCY` |
| sáb 05-12 | 19:00 | largo | **Haití era más rico que República Dominicana. ¿Qué pasó?** v2 (sin imágenes relámpago, gráfico de años grande; carátula GPT `salida/caratulas/haiti-rd-a.png`) | Haití 4,14 | ✓ nube v2 (run 46564272894) | programado `T1eBkqA59N4` (carátula GPT; Studio lo dejó sin fecha → publishAt puesto y verificado por API); borrador viejo `l-hAd_pfL_Q` privado "(versión anterior)" |
| dom 06-12 | 13:00 | Short DATO | Costa Rica le ganaba a Panamá en 1990. ¿Qué pasó? | ✓ r2 4,29 | ✓ nube | programado `cICCR3RUX6c` |

Por qué cambió el plan tentativo del 25-11: el largo del jueves pasó de Uruguay–Paraguay a **Perú vs Argentina (inflación)**, tema con outlier
medido (Mapa y Dinero 158 K) y n.º 2 de la tabla de `/home/santiago/projects/yt/_propuestas/2026-11-26-viral-numeros-rojos.md` §2.1
(sugerencia 2: "el primer largo de cada semana, el tema de mayor demanda medida"); Uruguay–Paraguay quedó de respaldo del lunes. Potosí salió
(España ≠ LatAm, puntaje 16). Sáb 05-12: Chile vs Portugal (de la cola) en vez del "bolsillo" (no había par con paradoja limpia en el catálogo).
Ojo: dom 29-11 (Perú inflación) y jue 03-12 (tráiler Perú–Argentina) repiten tema en 5 días; se aceptó porque el del jueves empuja al largo.
Medición el lun 07-12: criterio (e) de Shorts (subs por 1.000 vistas ≥ 2, "se queda" ≥ 50 %) + clics de los tráileres al largo.

## 🔒 Hito del jue 2026-11-19 17:00 → semana 2026-11-23 (lun) → 2026-11-29 (dom) · preparado el 18-11 noche

> **Desde el lun 23-11 el canal es SOLO DE LARGOS** (lun y jue 19:00; `docs/ESTRATEGIA.md` §00, decisión 2026-11-18). No se
> escriben guiones de Shorts. Todo largo nuevo: título del molde (`GUION.md` §10b), arranque con escena (§3b, lo valida
> `generar-guiones`), carátula del molde (`docs/PEDIDO-CARATULA-MOLDE.md`) y tema de comparación entre países (nunca solo Chile:
> eso es de Entender Chile).

| Día | Hora | Largo | Estado | Modelado sobre (outlier, vistas) | Por qué |
|---|---|---|---|---|---|
| lun 23-11 | 13:00 | (Short Irlanda `8JBkI1LW1B4`, ya programado; último Short del canal) | programado | — | se queda |
| lun 23-11 | 19:00 | **¿Por qué Irlanda creció 25 % en un año y su gente no?** (`3m2VqXoQIO0`, retitulado el 18-11) | programado | — | ranura ocupada desde el rescate del 15-11 |
| jue 26-11 | 19:00 | **¿Por qué Nueva Zelanda se hizo rica y Chile no?** — escena de arranque candidata: un barco frigorífico zarpa de Port Chalmers (Dunedin) en febrero de 1882 con carne congelada hacia Londres (el "Dunedin", 15-02-1882; verificar), mientras Chile vive del salitre de Iquique y Antofagasta | **programado `n8fV62smf04`** (publishAt 2026-11-26T22:00Z verificado por API; carátula GPT puesta) | Fortune of Nations, "¿Por qué Australia se hizo rica y Argentina no?" 67 K, 202 comentarios ← https://www.youtube.com/watch?v=ij_ab_gDcyU | mismo molde y mismo dataset (Maddison/WDI); los dos son exportadores de materias primas del sur, lejos de todo; audiencia CL (70 %+) dentro |
| (jue 26-11 alternativa) | 19:00 | **GTA 6 en números** — SOLO si al jue 19-11 17:00 Take-Two publicó **cifras oficiales** de ventas (comunicado o reporte; nunca estimaciones de Sensor Tower como si fueran oficiales). Si entra, toma el jue 26 y Nueva Zelanda pasa al lun 30-11 | **descartado el jue 19-11 14:00**: sin cifras oficiales de Take-Two (solo "sin precedentes" de Zelnick sin unidades y estimaciones de analistas) | propuesta `/home/santiago/projects/yt/_propuestas/2026-11-18-gta6.md` §5B/§7 | la ola dura 1–2 semanas; sin imágenes del juego, tráilers, logos ni tipografía que lo imite; comparación con taquillas, giras y PIB de países LatAm |

**Ritual del jue 19-11 (sesión multicanal, regla "cerrar frentes"):** semana 23→29 = lun 23 Irlanda `3m2VqXoQIO0` y jue 26 Nueva
Zelanda (guion `contenido/backlog/tesis-por-que-nueva-zelanda-se-hizo-rica.json`, carátula GPT del molde `salida/caratulas/nueva-zelanda-chile.png`,
revisada). Los Shorts que siguen programados (Japón sáb 21, Colombia dom 22, Irlanda lun 23, Corea mar 24) se quedan. El guion suelto
`tesis-chile-era-mas-pobre-que-mexico-en-1994.json` NO se produce (repite tema y no pasa el validador).

**Esqueleto semana lun 30-11 → dom 06-12 (guiones el jue 26-11 17:00):** lun 30-11 19:00 y jue 03-12 19:00, dos largos de la cola de
abajo (sugerido: 1 = Potosí/España, 4 = Uruguay vs Paraguay). Si Take-Two publica ventas oficiales antes del jue 26, "GTA 6 en números"
toma el lun 30. Lectura del corte: lun 07-12 (ESTRATEGIA §00).

**Cola de largos (molde, sobre outliers del informe):**
1. ¿Por qué España no se hizo rica con la plata de Potosí? ← Curiosito 153 K https://www.youtube.com/watch?v=ZakfKXrgqJ4 (Bolivia/España).
2. ¿Por qué EE. UU. se hizo rico y Latinoamérica no? ← Fortune 160 K https://www.youtube.com/watch?v=iKXJVXbpnoA (usar con un par concreto: "¿Por qué Canadá se hizo rica y Argentina no?").
3. ¿Qué país de Latinoamérica será el próximo en hacerse rico? ← Fortune 109 K https://www.youtube.com/watch?v=FXfxW2dTW6M (cuidado: sin pronóstico como consejo; leer tendencias).
4. ¿Por qué Uruguay es más rico que Paraguay? / ¿Por qué Panamá se hizo rico y Costa Rica no? (rivalidad de vecinos, molde Borderline 201 K https://www.youtube.com/watch?v=zio__98MTL0).
Descartado por el reparto: "¿Por qué Santiago se hizo rico y Valparaíso no?" (tema solo chileno → Entender Chile).

## ⚠ Revisión de estrategia 2026-11-15 (agente de estrategia) — leer antes de planear la semana 23–29 (la parte de Shorts quedó derogada el 18-11)

- **Rescates del Draft** (Studio los dejó sin publicar el 11-09): largo Argentina `BQNaK5R-yrk` → **dom 15-11 19:00**; largo
  Irlanda `3m2VqXoQIO0` → **lun 23-11 19:00** (esa ranura ya está ocupada). Short Irlanda `8JBkI1LW1B4` PROGRAMADO lun 23-11 13:00 (2026-11-18, por API).
- **Desde el lun 23-11: largos lunes y jueves 19:00** (2/semana, `contenido/calendario.json`), Short diario 13:00.
  Semana 23–29: lun 23 = Irlanda (rescatado); jue 26 = largo nuevo con tema de la lista §4b.5 de GUION.md (bolsillo o
  rivalidad con Chile/Argentina; candidato: Chile vs Argentina, cuánto rinde la plata en cada uno (ingreso por persona en dólares
  vs corregido por precios, WDI); el título sale de la cifra que dé `verificar-cifras`, no al revés).
- Shorts nuevos: gancho §4b (sin "Según…", ≤ 14 palabras, 30–40 s). Los 6 del backlog 16–22 ya guionados se publican tal cual
  (llevan el cold open de la plantilla si se renderizan desde hoy). Resumen de 1 página: `/home/santiago/projects/yt/_propuestas/nr-estrategia-2026-11-15.md`.

## Semana 2026-11-16 → 2026-11-22 (agregada 2026-11-13 04:00 por el agente de guiones)

**6 de 10 con guion** (6 Shorts `grafico` en `contenido/backlog/`, `verificar-cifras` exit 0). **Faltan los 3 largos `tesis`** (lun 16, mié 18, vie 20 19:00) y el Short del dom 22. Los largos fallaron los validadores de `generar-guiones`: palabras 'compra/vende' en la voz, enumeraciones sin iconos/versus, esperas > 3 s antes de un gráfico; reintentar con la ayuda de reglas en `--tema` (ver nrchain2). Orden sugerido: Panamá (lun), México TLCAN (mié), Venezuela (vie).

| Día | Hora | Formato | Tema | Estado | Guion |
|---|---|---|---|---|---|
| 11-16 | 13:00 | short grafico | Panamá pasó a Chile en 2012 y no lo volvió a soltar | guion | contenido/backlog/grafico-panama-paso-a-chile-en-2012-y-no-lo.json |
| 11-16 | 19:00 | largo tesis | Panamá pasó a Chile en 2012. ¿Cómo lo hizo? | idea · ⚠ falta guion | — |
| 11-17 | 13:00 | short grafico | Venezuela producía en 2022 menos de la mitad que en 1960 | guion | contenido/backlog/grafico-venezuela-producia-en-2022-menos.json |
| 11-18 | 13:00 | short grafico | Exportar pesa el triple en México. Su ingreso subió 22 % | guion | contenido/backlog/grafico-exportar-pesa-el-triple-en-mexico-su.json |
| 11-18 | 19:00 | largo tesis | México firmó el TLCAN y creció un 19 % en 30 años | idea · ⚠ falta guion | — |
| 11-19 | 13:00 | short grafico | Noruega y Venezuela casi empataban en 1970. En 2022, 17 a 1 | guion | contenido/backlog/grafico-noruega-y-venezuela-casi-empataban.json |
| 11-20 | 13:00 | short grafico | Corea gasta 12 veces más que Chile en investigar | guion | contenido/backlog/grafico-corea-gasta-12-veces-mas-que-chile.json |
| 11-20 | 19:00 | largo tesis | Venezuela tenía el doble que España en 1960. Hoy, un sexto | idea · ⚠ falta guion | — |
| 11-21 | 13:00 | short grafico | Japón creció un 28 % en 33 años. Corea casi lo alcanza | guion | contenido/backlog/grafico-japon-crecio-un-28-en-33-anos-corea-casi.json |
| 11-22 | 13:00 | short grafico | (vacío: Perú 6.261 % descartado, no cuadró verificar-cifras) | idea · ⚠ falta guion | — |

## Plan (JSON)

```json
{
  "version": 1,
  "canal": "numeros-rojos",
  "zona": "America/Santiago",
  "actualizado": "2026-12-31T22:15:00Z",
  "semanas": [
    {
      "inicio": "2026-12-28",
      "fin": "2027-01-03",
      "rol": "en-curso"
    },
    {
      "inicio": "2027-01-04",
      "fin": "2027-01-10",
      "rol": "siguiente"
    }
  ],
  "ranuras": [
    {
      "fecha": "2026-11-07",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Chile le ganaba 3 a 1 a Corea. En 1982 se dio vuelta",
      "tipo": "serie",
      "serie": "El país que fue rico",
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/grafico-chile-corea-cruce.json",
      "videoId": "LLiqQewooNI",
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "lanzamiento; teaser del largo Chile-Corea del domingo (H5)",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-08",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Panamá estaba bajo Chile en 1990. Hoy le saca un 20 %",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/grafico-panama-chile.json",
      "videoId": "9SmuQH7bghE",
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "H2 LatAm; país sin cubrir (audiencia PA/CO); Short suelto antes del largo",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-08",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Chile era 3 veces más rico que Corea. ¿Qué pasó?",
      "tipo": "serie",
      "serie": "El país que fue rico",
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/tesis-chile-corea.json",
      "videoId": "eTq0TBuEWIs",
      "referente": "Los Ecomonos (largo 9–12 min, una pregunta)",
      "porQue": "primer largo (excepción: domingo); H1 comparación + H2 LatAm; contradicción medible con WDI",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-09",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "España tenía la mitad que Argentina. Hoy tiene el doble",
      "tipo": "serie",
      "serie": "El país que fue rico",
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/grafico-argentina-espana.json",
      "videoId": "mx9le_OLFx8",
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "Short derivado del largo de las 19:00 (H5)",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-09",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Argentina era más rica que Alemania. ¿Qué pasó después?",
      "tipo": "serie",
      "serie": "El país que fue rico",
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/tesis-argentina-rica.json",
      "videoId": "b1F1JlfZwIw",
      "referente": "Los Ecomonos (largo 9–12 min, una pregunta)",
      "porQue": "primera ranura normal (lunes); H2 LatAm; Maddison CC BY",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-10",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Lo que valían $1.000 chilenos en 2010 y lo que valen hoy",
      "tipo": "contingente",
      "serie": "Cuánto rinde tu sueldo",
      "contingencia": {
        "hecho": "INE Chile publica el IPC de octubre de 2026 (08:00)",
        "fecha": "2026-11-06",
        "url": "https://www.ine.gob.cl/docs/default-source/prensa-y-comunicacion/calendario/calendario-de-publicaciones.pdf"
      },
      "estado": "idea",
      "guion": null,
      "videoId": null,
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "contingencia de 4 días (IPC); audiencia CL; abre la serie del sueldo",
      "bloqueo": "sin guion: se genera el vie 11-06 con el dato del INE (URL oficial); verificar la cifra el 2026-11-06"
    },
    {
      "fecha": "2026-11-11",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Irlanda produce el doble que Alemania. Gasta lo mismo",
      "tipo": "serie",
      "serie": "El indicador que nadie mira",
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/grafico-irlanda-consumo.json",
      "videoId": "yJV1sIgJJQ8",
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "Short derivado del largo de las 19:00 (H5)",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-11",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Irlanda creció un 25 % en un año. Su gente, un 2 %",
      "tipo": "evergreen",
      "serie": "El indicador que nadie mira",
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/tesis-irlanda-pib.json",
      "videoId": "m_Lp1dgEsvA",
      "referente": "Los Ecomonos (largo 9–12 min, una pregunta)",
      "porQue": "H2: primer tema global (contraste con LatAm); PIB vs INB en WDI; reemplaza al de Uruguay",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-12",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "México gastaba el doble que Chile. En 2025, gasta menos",
      "tipo": "evergreen",
      "serie": "El indicador que nadie mira",
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-07-grafico-mexico-gastaba-el-doble-que-chile.json",
      "videoId": "k8gTTX8R9Ao",
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "abre la serie del indicador (consumo de los hogares por persona, WDI); la idea de la casa queda en la cola sin dataset con licencia",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-13",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "La inflación de octubre de Argentina en un gráfico de 30 años",
      "tipo": "contingente",
      "serie": "El país que fue rico",
      "contingencia": {
        "hecho": "INDEC publica el IPC nacional de octubre de 2026",
        "fecha": "2026-11-12",
        "url": "https://www.indec.gob.ar/ftp/cuadros/publicaciones/calendario_2sem2026.pdf"
      },
      "estado": "idea",
      "guion": null,
      "videoId": null,
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "contingencia de 1 día; audiencia AR ya captada por el largo del lunes; enlaza a ese largo",
      "bloqueo": "sin guion: esperar el dato (INDEC 2026-11-12, 16:00 ART); render la madrugada del 13; si no está a las 06:00 entra el reemplazo 1"
    },
    {
      "fecha": "2026-11-13",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "¿Por qué Uruguay es el país más caro de Sudamérica?",
      "tipo": "evergreen",
      "serie": "Cuánto rinde tu sueldo",
      "contingencia": null,
      "estado": "idea",
      "guion": null,
      "videoId": null,
      "referente": "Los Ecomonos (largo 9–12 min, una pregunta)",
      "porQue": "H2 LatAm; audiencia UY/AR que llega con Argentina; nivel de precios PPA (WDI); alternativa: Panamá",
      "bloqueo": "sin guion: encargar a generar-guiones (largo nuevo; Uruguay o Panamá)"
    },
    {
      "fecha": "2026-11-14",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Uruguay cobra más caro que cualquier vecino: el índice de precios en un gráfico",
      "tipo": "serie",
      "serie": "Cuánto rinde tu sueldo",
      "contingencia": null,
      "estado": "idea",
      "guion": null,
      "videoId": null,
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "Short derivado del largo del viernes (H5)",
      "bloqueo": "sin guion: depende del largo de Uruguay"
    },
    {
      "fecha": "2026-11-15",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Bolivia tenía 15.000 millones en reservas. En 2024, 2.000",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-07-grafico-bolivia-tenia-15-000-millones.json",
      "videoId": "fHVOchMTSE0",
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "H2 LatAm; país sin cubrir; sale de la cola de reemplazos",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-16",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Panamá pasó a Chile en 2012 y no lo volvió a soltar",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/grafico-panama-paso-a-chile-en-2012-y-no-lo.json",
      "videoId": "KXbVulf_zZc",
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "Short teaser del largo de Panamá (H5)",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-16",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Panamá produce más que Chile. Su gente consume menos",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/tesis-panama-produce-mas-que-chile-su-gente.json",
      "videoId": "vRrVLHRROnA",
      "referente": "Los Ecomonos (largo 9–12 min, una pregunta)",
      "porQue": "largo pendiente: 3 intentos fallaron validadores (consejo financiero/enumeración/ritmo) y se cortó por límite de uso",
      "bloqueo": "carátula GPT puesta por el agente de carátulas; rescatado de Draft con BORRADOR=1"
    },
    {
      "fecha": "2026-11-17",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Venezuela producía en 2022 menos de la mitad que en 1960",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/grafico-venezuela-producia-en-2022-menos.json",
      "videoId": "3_oHrD018nY",
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "H2 LatAm; sin opinión política",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-18",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Exportar pesa el triple en México. Su ingreso subió 22 %",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/grafico-exportar-pesa-el-triple-en-mexico-su.json",
      "videoId": "6VVjuWsOVQE",
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "H2 LatAm; WDI 2025",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-18",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "México era más rico que Chile. ¿Qué pasó?",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/tesis-mexico-producia-29-mas-que-chile-en-1994.json",
      "videoId": "419I0beU4SA",
      "referente": "Los Ecomonos (largo 9–12 min, una pregunta)",
      "porQue": "largo pendiente: 3 intentos fallaron validadores (consejo financiero/enumeración/ritmo) y se cortó por límite de uso",
      "bloqueo": "carátula PROVISORIA (Remotion); pendiente GPT (largos-sin-caratula.md)"
    },
    {
      "fecha": "2026-11-19",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Noruega y Venezuela casi empataban en 1970. En 2022, 17 a 1",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/grafico-noruega-y-venezuela-casi-empataban.json",
      "videoId": "l2WHrXxAxng",
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "mismo petróleo, dos destinos",
      "bloqueo": null
    },
    {
      "tipo": "contingente",
      "serie": null,
      "contingencia": {
        "hecho": "Lanzamiento de GTA 6 (PS5 y Xbox Series)",
        "fecha": "2026-11-19",
        "url": "https://www.xbox.com/es-CL/games/store/grand-theft-auto-vi/9NL3WWNZLZZN"
      },
      "guion": "contenido/guiones/2026-11-19-grafico-gta6-horas-sueldo-minimo.json",
      "videoId": "AgGIMWE67oI",
      "referente": "propuesta 2026-11-18-gta6.md §5B",
      "porQue": "excepción puntual a 'solo largos' (sesión principal, 18-11): tema de demanda enorme; precios Xbox Store leídos el 18-11; sin imágenes del juego; render en GitHub Actions (run 44450277857), subido por Studio y publishAt verificado por API (2026-11-20T16:00Z)",
      "bloqueo": null,
      "fecha": "2026-11-20",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "¿Cuántas horas de sueldo mínimo cuesta GTA 6 en tu país?",
      "estado": "programado"
    },
    {
      "fecha": "2026-11-20",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Venezuela era más rica que España. ¿Qué pasó?",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/tesis-venezuela-doblaba-a-espana-en-1960.json",
      "videoId": "PpkBOxDMuLg",
      "referente": "Los Ecomonos (largo 9–12 min, una pregunta)",
      "porQue": "largo pendiente: 3 intentos fallaron validadores (consejo financiero/enumeración/ritmo) y se cortó por límite de uso",
      "bloqueo": "carátula GPT puesta; rescatado de Draft"
    },
    {
      "fecha": "2026-11-21",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Japón creció un 28 % en 33 años. Corea casi lo alcanza",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/grafico-japon-crecio-un-28-en-33-anos-corea-casi.json",
      "videoId": "Vp8sDNnlmUw",
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "evergreen",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-22",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Colombia casi duplicó su ingreso. Chile casi lo triplicó",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/grafico-colombia-casi-duplico-su-ingreso-chile.json",
      "videoId": "4F169bS8QJA",
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "cola: Perú inflación; Bolivia; China LatAm",
      "bloqueo": null
    },
    {
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "guion": null,
      "videoId": "8JBkI1LW1B4",
      "referente": null,
      "porQue": "último Short del canal (rescatado del Draft, programado por API el 18-11)",
      "bloqueo": null,
      "fecha": "2026-11-23",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Irlanda produce el doble que Alemania. Gasta lo mismo",
      "estado": "programado"
    },
    {
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "guion": "contenido/backlog/tesis-irlanda-pib-v2.json",
      "videoId": "3m2VqXoQIO0",
      "referente": null,
      "porQue": "rescatado del Draft; retitulado al molde el 18-11",
      "bloqueo": null,
      "fecha": "2026-11-23",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "¿Por qué Irlanda creció 25 % en un año y su gente no?",
      "estado": "programado"
    },
    {
      "fecha": "2026-11-24",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Corea gasta 12 veces más que Chile en investigar",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/backlog/grafico-corea-gasta-12-veces-mas-que-chile.json",
      "videoId": "7z5bMWnsmH0",
      "referente": "Data Is Beautiful narrado (un gráfico que sorprende)",
      "porQue": "serie El país que fue rico; corrido del vie 20 al mar 24-11 13:00 (18-11, por API) para la contingencia GTA 6",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-26",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Chile se acercó a Nueva Zelanda en 1928. ¿Qué pasó?",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-25-grafico-chile-casi-alcanzo-a-nueva-zelanda.json",
      "videoId": "K1y43ptjkvs",
      "referente": null,
      "porQue": "tráiler del largo de las 19:00 (GUION §4c-A)",
      "bloqueo": null
    },
    {
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "guion": "contenido/backlog/tesis-por-que-nueva-zelanda-se-hizo-rica.json",
      "videoId": "n8fV62smf04",
      "referente": "Fortune of Nations ES, ¿Por qué Australia se hizo rica y Argentina no? (67 K) https://www.youtube.com/watch?v=ij_ab_gDcyU",
      "porQue": "molde de los canales nuevos (GUION §10b) + arranque con escena (§3b); si Take-Two publica ventas oficiales al jue 19 17:00, esta ranura es 'GTA 6 en números' y NZ pasa al lun 30 · GTA descartado el 19-11 (sin cifras oficiales de Take-Two)",
      "bloqueo": null,
      "fecha": "2026-11-26",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "¿Por qué Nueva Zelanda se hizo rica y Chile no?",
      "estado": "programado"
    },
    {
      "fecha": "2026-11-27",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Un chileno vive más que un estadounidense. ¿Cómo?",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-25-grafico-un-chileno-vive-mas.json",
      "videoId": "AuMaUJ9CHy4",
      "referente": null,
      "porQue": "Short de dato (§4c-B): bolsillo/vida",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-28",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Argentina le sacaba 55 % a Chile en 1990. Hoy va detrás",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-25-grafico-argentina-le-sacaba-55-a-chile-en-1990.json",
      "videoId": "_BbvmhwQ_9g",
      "referente": "Chile-Corea 649 (cruce)",
      "porQue": "rivalidad de vecinos con cruce",
      "bloqueo": null
    },
    {
      "fecha": "2026-11-29",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Perú tuvo más de 7.000 % de inflación. Hoy, menos que Chile",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-25-grafico-peru-tuvo-mas-de-7-000-de-inflacion-hoy.json",
      "videoId": "FQp6ZZQJ-M0",
      "referente": null,
      "porQue": "rivalidad + bolsillo (precios)",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-01",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Argentina producía más que Uruguay. Desde 2014, al revés",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-26-grafico-argentina-producia-mas-que-uruguay-desde.json",
      "videoId": "3vTK9EZLDlY",
      "referente": "Chile-Corea cruce 649",
      "porQue": "rivalidad de vecinos",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-02",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Un puertorriqueño produce más que un panameño. Y son menos",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-26-grafico-un-puertorriqueno-produce-mas.json",
      "videoId": "DzmImUcyySs",
      "referente": "Curiosito 135 K",
      "porQue": "outlier de referente",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-03",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "En 2024, Argentina 208 % y Perú 5 %. En 1990, al revés (tráiler)",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-27-grafico-argentina-208-peru-5-en-1990-era-al.json",
      "videoId": "Lhk4vEHPttE",
      "referente": null,
      "porQue": "tráiler §4c-A",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-03",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Perú tuvo peor inflación que Argentina. ¿Qué pasó?",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-27-tesis-peru-tuvo-peor-inflacion-que-argentina.json",
      "videoId": "GPI5h-uw66M",
      "referente": "Mapa y Dinero 158 K",
      "porQue": "demanda medida (viral §2.1 n.º 2)",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-04",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Singapur y Chile iban casi parejos en 1960. ¿Qué pasó?",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-26-grafico-singapur-y-chile-iban-casi-parejos.json",
      "videoId": "aLEBv-UO1JE",
      "referente": "Fortune ES 313 K",
      "porQue": "outlier de referente",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-05",
      "hora": "11:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "En 1954, Haití era más rico que su vecino. ¿Qué pasó? (tráiler de Haití)",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-26-grafico-haiti-iba-adelante-trailer.json",
      "videoId": "EPyqg1wKfSc",
      "referente": null,
      "porQue": "tráiler §4c-A",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-05",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Portugal producía 2,5 veces lo de Chile. Hoy, 1,4",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-26-grafico-portugal-producia-2-5-veces-lo-de-chile.json",
      "videoId": "zWQmrZk0pCY",
      "referente": null,
      "porQue": "cola de reemplazos (Chile vs país europeo)",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-05",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Haití era más rico que República Dominicana. ¿Qué pasó?",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-26-tesis-haiti-republica-dominicana.json",
      "videoId": "T1eBkqA59N4",
      "referente": "Mapas Mudos 1,62 M",
      "porQue": "tema de mayor demanda medida del nicho; Santiago lo aprobó el 30-11 (\"muy bueno\") pidiendo un mínimo de permanencia por imagen → re-render v2 en la nube",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-06",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Costa Rica le ganaba a Panamá en 1990. ¿Qué pasó?",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-11-26-grafico-costa-rica-le-ganaba-a-panama-en-1990.json",
      "videoId": "cICCR3RUX6c",
      "referente": "largo Panamá CTR 6,5 %",
      "porQue": "rivalidad de vecinos",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-07",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Paraguay crece más rápido que Uruguay. Y queda más lejos",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-07-grafico-paraguay-crece-mas-rapido-que-uruguay.json",
      "videoId": "7En5VDCaipY",
      "referente": null,
      "porQue": "tráiler del largo del día",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-07",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "¿Por qué Uruguay se hizo rico y Paraguay no?",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-07-tesis-por-que-uruguay-se-hizo-rico-y-paraguay.json",
      "videoId": "1z-GqyVu2-0",
      "referente": null,
      "porQue": "respaldo aprobado (rivalidad de vecinos)",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-08",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Un guyanés producía menos que medio chileno. Hoy, 2,7 veces",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-07-grafico-guyana-producia-menos-de-la-mitad.json",
      "videoId": "BCjyOnKk1kA",
      "referente": null,
      "porQue": "Short DATO: par no hecho con cruce claro",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-09",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "México era más rico que Polonia. ¿Qué pasó?",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-07-grafico-mexico-superaba-a-polonia-hoy-polonia-lo.json",
      "videoId": "UQhBXRJ6xFo",
      "referente": null,
      "porQue": "Short DATO: par no hecho con cruce claro",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-10",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Ecuador usa el dólar y Perú no. Su inflación, casi igual",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-07-grafico-ecuador-usa-el-dolar-y-peru-no-sus.json",
      "videoId": "PLp9KjKuZ88",
      "referente": null,
      "porQue": "tráiler del largo del día",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-10",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Ecuador adoptó el dólar y Perú no. ¿Quién ganó?",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-07-tesis-ecuador-peru-dolar.json",
      "videoId": "hRv0THGMPk4",
      "referente": "competidor 125 K (Ecuador vs Perú dólar)",
      "porQue": "molde Haití, par con demanda medida",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-11",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Bolivia era más rica que Vietnam. ¿Qué pasó?",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-07-grafico-bolivia-producia-2-5-veces-lo-de-vietnam.json",
      "videoId": "AjsFHND-spM",
      "referente": null,
      "porQue": "Short DATO: par no hecho con cruce claro",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-12",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Brasil era más rico que Dominicana. ¿Qué pasó?",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-07-grafico-republica-dominicana-le-gana-a-brasil.json",
      "videoId": "n7YcWwqupvY",
      "referente": null,
      "porQue": "Short DATO: par no hecho con cruce claro",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-13",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Costa Rica era más pobre que México. ¿Qué pasó?",
      "tipo": "evergreen",
      "serie": null,
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-07-grafico-costa-rica-paso-a-mexico-en-2016-y-vive.json",
      "videoId": "Y0YuFr1AWwo",
      "referente": null,
      "porQue": "Short DATO: par no hecho con cruce claro",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-14",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "¿Dónde suben menos los precios: en Perú o en Ecuador?",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": "viral Ecuador–Perú (13-12)",
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-14-grafico-donde-suben-menos-los-precios-en-peru.json",
      "videoId": "k5B0LfgnuuA",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-23",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Desde 2000, Perú creció casi el doble que Ecuador",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": "viral Ecuador–Perú (13-12)",
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-15-grafico-desde-2000-peru-crecio-el-doble.json",
      "videoId": "BYvpBTIjuCQ",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-16",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Perú tiene banco central autónomo. ¿Se nota en los precios?",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": "viral Ecuador–Perú (13-12)",
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-16-grafico-peru-tiene-banco-central-autonomo-se.json",
      "videoId": "l-0E0wkMBd0",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-15",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Perú y Bolivia partieron iguales. Luego, rumbos opuestos",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": "viral Ecuador–Perú (13-12)",
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-17-grafico-peru-y-bolivia-partieron-iguales-luego.json",
      "videoId": "GHKEowWs0_A",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-15",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Bolivia nacionalizó el gas y Perú no. ¿Quién ganó?",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": "viral Ecuador–Perú (13-12)",
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-15-tesis-bolivia-gas.json",
      "videoId": "3zvq8JBgSpM",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-18",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Las reservas de Bolivia cayeron 87 %. Las de Perú subieron",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": "viral Ecuador–Perú (13-12)",
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-18-grafico-las-reservas-de-bolivia-cayeron-87.json",
      "videoId": "-YjLB2KgTIY",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-19",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Perú produce más. Bolivia tenía menos pobreza en 2024",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": "viral Ecuador–Perú (13-12)",
      "estado": "programado",
      "guion": "contenido/guiones/2026-12-19-grafico-peru-produce-mas-por-persona-bolivia.json",
      "videoId": "XMkdjtQvwyw",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-20",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "En 1994 Perú vendió sus teléfonos… (tráiler Perú–Chile)",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": "viral Ecuador–Perú (13-12)",
      "estado": "sin fecha (privado: su voz dice \"de hoy\")",
      "guion": "contenido/guiones/2026-12-20-grafico-en-1994-peru-vendio-sus-telefonos-chile.json",
      "videoId": "x3uu8pvszYU",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral",
      "bloqueo": "largo reemplazado por OeKE1atx34Y"
    },
    {
      "fecha": "2026-12-17",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Perú casi alcanza a Chile en tamaño. ¿Quién vive mejor?",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": "viral Ecuador–Perú (13-12)",
      "estado": "publicado",
      "guion": "contenido/guiones/2026-12-17-tesis-peru-chile-alcanza.json",
      "videoId": "OeKE1atx34Y",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-21",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "México se ató a EE. UU. y Perú no. ¿Quién ganó?",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "estado": "en contenido/semana (sube la nube)",
      "guion": "contenido/semana/2026-12-21-1300-grafico-mexico-peru-crecimiento.json",
      "videoId": null,
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral; ritual nube 17-12",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-22",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Bolivia fijó el dólar y Paraguay no. ¿Y los precios?",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/semana/2026-12-22-1300-grafico-bolivia-paraguay-dolar.json",
      "videoId": "jO8QeGZA2tw",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral; ritual nube 17-12",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-24",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "México duplicó su sueldo mínimo. ¿Y Perú? (tráiler)",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/semana/2026-12-24-1300-grafico-mexico-peru-minimo-trailer.json",
      "videoId": "DmrGCoZK9M4",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral; ritual nube 17-12",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-20",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Perú dejó de pagar y Colombia no. Hoy casi empatan (tráiler)",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/semana/2026-12-24-1300-grafico-peru-colombia-trailer.json",
      "videoId": "NnBAOtzbA6g",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral; ritual nube 17-12",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-20",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Perú dejó de pagar su deuda y Colombia no. ¿Quién ganó?",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/semana/2026-12-20-1900-tesis-peru-colombia-deuda.json",
      "videoId": "XgSMP9fnH2g",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral; ritual nube 17-12",
      "bloqueo": "carátula provisional del render hasta que llegue la GPT"
    },
    {
      "fecha": "2026-12-25",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Paraguay cobra 10 % a las empresas. Perú, casi el triple",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/semana/2026-12-25-1300-grafico-paraguay-peru-impuestos.json",
      "videoId": "HsLFgqCSMVY",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral; ritual nube 17-12",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-26",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Costa Rica no tiene ejército. ¿Vive mejor que Perú?",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/semana/2026-12-26-1300-grafico-costa-rica-peru-ejercito.json",
      "videoId": "xMnLjQcJo30",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral; ritual nube 17-12",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-27",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Perú pasó a Venezuela en 2017. ¿Fueron los precios? (tráiler)",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "estado": "publicado",
      "guion": "contenido/semana/2026-12-27-1300-grafico-venezuela-peru-trailer-v2.json",
      "videoId": "u7736GkhMkY",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral; ritual nube 17-12",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-27",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Venezuela controló precios y Perú los liberó. ¿Quién ganó?",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "estado": "publicado",
      "guion": "contenido/semana/2026-12-27-1900-tesis-venezuela-peru-precios-v2.json",
      "videoId": "mO2HLdppeXU",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "eje andino tras el viral; ritual nube 17-12",
      "bloqueo": null
    },
    {
      "fecha": "2026-12-24",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "México duplicó su sueldo mínimo y Perú no. ¿Quién ganó?",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": "alza del mínimo de Perú (1-X-2026) y de México 2027",
      "estado": "programado",
      "guion": "contenido/semana/2026-12-24-1900-tesis-mexico-peru-minimo.json",
      "videoId": "RB32M2r7yzs",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "tema de bolsillo, país grande para la audiencia peruana",
      "bloqueo": "carátula GPT v2 pedida"
    },
    {
      "fecha": "2026-12-28",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Argentina le puso cepo al dólar. ¿Le fue mejor que a Perú?",
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "estado": "programado",
      "guion": "contenido/semana/2026-12-24-1300-grafico-argentina-peru-cepo.json",
      "videoId": "KopmjK97L9I",
      "referente": "hRv0THGMPk4 (viral propio)",
      "porQue": "movido del jue 24",
      "bloqueo": null
    },
    {
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "referente": "hRv0THGMPk4 (viral propio)",
      "bloqueo": null,
      "videoId": "cFlmbAzBeco",
      "fecha": "2026-12-30",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "¿Por qué Perú atrae más inversión que Ecuador?",
      "estado": "programado",
      "guion": "contenido/semana/2026-12-30-1300-grafico-peru-ecuador-inversion-trailer.json",
      "porQue": "anticipo del largo del jue 31 (revisor r2 4,14)"
    },
    {
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "referente": "hRv0THGMPk4 (viral propio)",
      "bloqueo": null,
      "videoId": "2jA3FGpsGuM",
      "fecha": "2026-12-31",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Perú tiene TLC con EE. UU. y Ecuador no. ¿Quién ganó?",
      "estado": "programado",
      "guion": "contenido/semana/2026-12-31-1900-tesis-peru-ecuador-tlc.json",
      "porQue": "hermano del viral Ecuador–Perú (revisor r2 4,63)"
    },
    {
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "referente": "hRv0THGMPk4 (viral propio)",
      "bloqueo": null,
      "videoId": "F2BY7prG6tA",
      "fecha": "2027-01-01",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Perú agrandó su colchón de dólares. ¿Y Argentina?",
      "estado": "programado",
      "guion": "contenido/semana/2027-01-01-1300-grafico-argentina-peru-reservas-trailer.json",
      "porQue": "anticipo del largo del dom 03 (r3-delta 4,14)"
    },
    {
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "referente": "hRv0THGMPk4 (viral propio)",
      "bloqueo": null,
      "videoId": "TrYMgrSH6Iw",
      "fecha": "2027-01-03",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Argentina cerró el dólar y Perú lo soltó. ¿Qué pasó?",
      "estado": "programado",
      "guion": "contenido/semana/2027-01-03-1900-tesis-argentina-peru-dolar.json",
      "porQue": "el otro país toma la decisión y Perú es el \"no\" (r3 4,38)"
    },
    {
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "referente": "hRv0THGMPk4 (viral propio)",
      "videoId": null,
      "fecha": "2027-01-04",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Perú tiene Machu Picchu y Dominicana, los turistas",
      "estado": "en contenido/semana, sube la nube",
      "guion": "contenido/semana/2027-01-04-1300-grafico-peru-dominicana-turismo.json",
      "porQue": "dato entre dos países, tema nuevo (turismo); r1 4,14",
      "bloqueo": null
    },
    {
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "referente": "hRv0THGMPk4 (viral propio)",
      "videoId": null,
      "fecha": "2027-01-06",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "(vacía) anticipo de Chile–Perú Codelco",
      "estado": "vacía",
      "guion": null,
      "porQue": "su largo del jue 07 no aprobó; el anticipo (r2 4,14) dice 'mañana' y queda en contenido/reserva/",
      "bloqueo": "largo del jue 07 no aprobado"
    },
    {
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "referente": "hRv0THGMPk4 (viral propio)",
      "videoId": null,
      "fecha": "2027-01-07",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "(vacía) Chile guardó Codelco y Perú vendió sus minas. ¿Quién ganó?",
      "estado": "vacía",
      "guion": null,
      "porQue": "3 rondas: 3,75 / 4,13 / 3,88 (Verdad 3); a contenido/reserva/tesis-chile-peru-codelco.json",
      "bloqueo": "no aprobado por el revisor"
    },
    {
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "referente": "hRv0THGMPk4 (viral propio)",
      "videoId": null,
      "fecha": "2027-01-08",
      "hora": "13:00",
      "formato": "short",
      "plantilla": "grafico",
      "tema": "Ecuador dependía de sus represas y se quedó a oscuras",
      "estado": "en contenido/semana, sube la nube",
      "guion": "contenido/semana/2027-01-08-1300-grafico-ecuador-peru-luz-trailer.json",
      "porQue": "anticipo del largo del dom 10 (r3 4,14)",
      "bloqueo": null
    },
    {
      "tipo": "evergreen",
      "serie": "Vecinos: ¿quién ganó?",
      "contingencia": null,
      "referente": "hRv0THGMPk4 (viral propio)",
      "videoId": null,
      "fecha": "2027-01-10",
      "hora": "19:00",
      "formato": "largo",
      "plantilla": "tesis",
      "tema": "Ecuador apostó al agua. Perú sumó gas. ¿Quién quedó sin luz?",
      "estado": "en contenido/semana, sube la nube",
      "guion": "contenido/semana/2027-01-10-1900-tesis-ecuador-peru-luz.json",
      "porQue": "eje andino, decisión opuesta con resultado medible (apagones 2024); r2 4,38; carátula GPT puesta",
      "bloqueo": null
    }
  ]
}
```

# Revisión 2026-12-31 · En Números Rojos (ritual del jueves en la nube)

Semana objetivo: lun 2027-01-04 → dom 2027-01-10. **3 guiones aprobados y programados, 2 ranuras vacías.**

## Detectado
- Métricas API del 2026-12-31: **137 suscriptores** (131 el 24-12: +6 en 7 días). Horas de largos en 365 días ≈ 4.187 (meta 4.000, aproximado: el YPP solo cuenta videos públicos). Vistas de Shorts en 90 días: 18.298.
- Últimos 7 días (publicados): el mejor Short es "México duplicó su sueldo mínimo. ¿Y Perú?" (886 vistas, 80 % visto, +3 subs); el peor es "¿Por qué Perú atrae más inversión que Ecuador?" (47 vistas en su primer día, aún sin datos de retención). Venezuela–Perú (largo) 846 vistas con 32 % visto y +1 sub; México–Perú (largo) 322 vistas, 30 %.
- Los largos retienen 30–32 % y convierten casi nada en subs: el cuello de botella es la suscripción, no las horas.
- Red de esta sesión: sin api.worldbank.org, ourworldindata.org, Commons ni el servicio de voz; sí GitHub (raw). WebFetch no abrió casi ningún dominio oficial (gob.pe, bcrp, bancentral.gov.do): la verificación se apoyó en extractos de búsqueda cruzados entre fuentes independientes.
- El canal de pedidos a GPT de Entender Chile atiende un pedido por disparo: con dos pedidos en un mismo push, el segundo quedó en cola hasta dispararlo a mano (workflow_dispatch).

## Mejorado
- Tres guiones aprobados por revisores independientes, con correcciones de hecho que el validador de cifras no detecta: definiciones de turistas comparables (sin cruceristas ni excursionistas), Mazar no es el embalse más grande de Ecuador, cortes de abril de 2024, exageraciones de "casi por completo" y "no llovió" en el anticipo.
- El largo Codelco, aunque no aprobó, dejó documentados errores de lectura de indicadores (TX.VAL.MMTL.ZS.UN no cuenta el oro; brecha absoluta vs. relativa; precio del cobre 2021–2025).

## Herramientas exploradas
- Caché OWID de electricidad construida desde `owid/energy-data` en GitHub (Ember, CC BY 4.0, años desde 2000) cuando ourworldindata.org no responde: `share-electricity-hydro`, `-gas`, `-oil`, `electricity-generation`, `per-capita-electricity-generation`, `carbon-intensity-electricity`.
- Simulador temporal de voz (no commiteado) para correr `preparar-tesis` sin servicio de voz, probado además con todas las fotos fallando.

## Agregado
- `contenido/semana/`: lun 04 13:00 Short Perú–Dominicana (turismo), vie 08 13:00 anticipo y dom 10 19:00 largo Ecuador–Perú (electricidad), con su carátula.
- `contenido/reserva/`: largo y anticipo Chile–Perú (Codelco), con los cambios de la ronda 3 por aplicar.
- Informes de verificación en `contenido/verificaciones/` y veredictos en `salida/revisiones/guiones/`.

## Pendiente
- Mié 06 13:00 y jue 07 19:00 vacíos (el largo Codelco no aprobó en 3 rondas). Para una sesión humana: decidir si se rehace Codelco con los cambios de la ronda 3 (todos concretos) y un revisor nuevo, para otra semana; la carátula ya existe.
- Antes de producir: la nube repite `preparar-tesis` con voz real y fotos; si el largo del dom 10 falla, desprogramar su anticipo del vie 08 (dice "el domingo").
- Confirmar contra el PDF del Banco Central dominicano (dic. 2025) el total exacto de 2025 si se quiere poner en la descripción (hoy dice "unos 8,86 millones").
- Revisión del 12-01 de la decisión de 3 Shorts por semana (DECISIONES 2026-12-22): esta semana solo salen 2.

## Cumplimiento
- Cada video: idea distinta a lo publicado (turismo y electricidad son temas nuevos del canal); narrativa con gancho, desarrollo y giro; fuente nombrada en la voz y enlazada en la descripción (BCRD, MINCETUR/INEI, WDI CC BY 4.0, OWID/Ember CC BY 4.0, BCRP, prensa fechada).
- Títulos que cumplen lo que prometen (revisados por los revisores). Short 38–45 s estimado; largo 9:22–10:09 estimado, con 4 capítulos y texto 100 % nuevo.
- Tanda: ganchos distintos; estructuras visuales distintas (barras y ranking en el Short del lunes; líneas, rótulos e iconos en el anticipo; líneas, contadores, iconos y mapas en el largo); descripciones distintas (el anticipo se reescribió para no copiar la del largo).
- Sin consejo financiero, legal ni médico, ni de inversión. Voz sintética dicha en la descripción. Sin imagen realista generada de una escena real ni voz clonada: no corresponde la casilla de contenido alterado (la carátula es una maqueta ilustrada, no una escena real).

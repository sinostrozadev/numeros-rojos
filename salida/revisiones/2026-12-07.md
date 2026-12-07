# Revisión 2026-12-07 — corte del 07-12 y semana 07→13 producida en una noche

## Detectado
- **El corte no se cumple.** Haití (`T1eBkqA59N4`): 703 impresiones, CTR 2,1 %, 27 vistas, duración media 3:38 (31 %) a ~30 h (umbral:
  1.500 y 5 %). Perú–Argentina: 8 impresiones y 2 vistas en 3 días. Largos a 28 días: CTR 2,9 %. 12 suscriptores. Shorts: 43,5 % "se queda",
  ≈ 1,0 sub por cada 1.000 vistas. Propuesta de pausar NR → decide Santiago (`docs/DECISIONES.md`).
- El revisor independiente rechazó en la ronda 1 los 9 guiones nuevos, todos por arreglos chicos. Patrón: 5 Shorts decían "Guyana/México
  produce" con un dato por persona; tráileres que copiaban frases del largo (B7).
- Defectos de render: el rótulo de un año ("2003", "2016") quedaba sobre el gráfico de la escena siguiente; "República Dominicana" se
  cortaba en el borde.
- `producir.yml`: un 2.º dispatch cancela el run pendiente. Studio: el "Switch account" desde una URL de canal falla cuando otro agente dejó
  el piloto en otro canal; los largos quedan sin fecha.

## Mejorado
- Plantilla `grafico`: el rótulo solo acompaña a su gráfico; la etiqueta final usa el nombre corto si no cabe. Polonia, Costa Rica y
  Dominicana re-renderizados con el arreglo.
- Subida: `herramientas/navegador/canal-raiz.mjs` (entra por la raíz de Studio) dentro del mismo `flock` que `subir-studio.mjs`;
  reintentos automáticos (`salida/tmp/subir-reintentos.sh`).

## Herramientas exploradas
- Analytics de Studio por video: la URL con `period-since_publish` da "Oops"; `period-lifetime` funciona entrando primero por la raíz.
- Cola serial para GitHub Actions (`salida/tmp/cola-nube.sh`): 9 renders en ~50 min sin perder ninguno.

## Agregado
- Semana 07→13 completa y verificada por API: 2 largos (Uruguay–Paraguay; Ecuador–Perú en molde Haití, ambos con carátula GPT) + 7 Shorts.
- Guiones en `contenido/guiones/2026-12-07-*`, veredictos en `salida/revisiones/guiones/`, carátulas y prompts en `salida/caratulas/`.

## Pendiente
- Decisión de Santiago: pausar NR o seguir.
- Si sigue: guiones de la semana 14→20 el jue 10-12 17:00; medir Ecuador–Perú (molde Haití) a 48 h el sáb 12-12.
- "Related video" de cada tráiler → su largo y comentario fijado el día de salida.

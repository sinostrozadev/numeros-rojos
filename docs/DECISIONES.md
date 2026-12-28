- 2026-11-05: propuesta aprobada por Santiago ('dale con todo'); nombre En Números Rojos (@enumerosrojos) decidido por Claude con autoridad delegada. Repo clonado de linea-punteada; contrato tesis/grafico en comun/guion.ts; fuentes de datos limitadas a WDI/OWID/manual-oficial (FMI fuera).
- 2026-11-05 (docs/marca): meta YPP por la ruta de horas (8.000 h ≈ 120.000 vistas de largos; base marzo–abril 2027, límite interno 2027-04-30); métrica que manda = mediana de vistas de largos a 7 d (apoyo: minutos/día, retención > 40 %, subs/día, CTR > 4 %). `docs/ESTRATEGIA.md`.
- 2026-11-05 (docs/marca): tope de 1 Short/día hasta el YPP (luego 3/semana) por el efecto medido por AIR de los Shorts sobre el RPM de largos; doblaje automático a inglés activo desde el día 1.
- 2026-11-05 (docs/marca): hipótesis H1–H5 abiertas (comparación de 2 países ≥ 2× mediana; LatAm > global; voz Jorge vs Lorenzo; doblaje EN ≥ 15 %; Short derivado ≥ 10 % de las vistas del largo) con criterio de falsación en ESTRATEGIA §8.
- 2026-11-05 (docs/marca): criterio de cierre fijado: 2027-05-31, mediana < 3.000 vistas/largo a 7 d y sin YPP proyectado antes del 2027-11-30.
- 2026-11-05 (docs/marca): canal-meta Los Ecomonos (video-meta "Comprar Coche vs Leasing, explicado con plátanos", 1,35 M); apoyo VisualEconomik y How Money Works. Diferencia defendida: datos primarios y fuente en pantalla, sin catastrofismo, mirada LatAm, sin personaje. `docs/META-REFERENTE.md`.
- 2026-11-05 (docs/marca): identidad visual: isotipo = línea de datos que sube en verde y cae en rojo hasta un punto rojo sobre grafito; banner 2560×1440 con zona segura; marca de agua "En Números Rojos" transparente. `marca-canal/` (generado con Playwright del navegador de bolita-lab, sin instalar nada). `src/marca/Logo.tsx` aún dibuja el isotipo de Línea Punteada: debe adoptar `marca-canal/logo.svg`.
- 2026-11-05 (docs/marca): plan semanal con las fechas reales del calendario (11-08 es domingo y 11-09 lunes): primer largo dom 11-08 19:00 (excepción), ranuras normales desde lun 11-09; largos de la semana siguiente: Argentina (lun), Uruguay (mié, tercer largo), Irlanda/PIB vs INB (vie, primer tema global para H2). Contingencias: IPC Chile oct (INE, 11-06) → Short mar 11-10; IPC Argentina oct (INDEC, jue 11-12) → Short vie 11-13.
- 2026-11-05 23:45: canal creado por Claude con el piloto (id UC8uOwislkGbnnfoqsJ_FgAw, @enumerosrojos); banner, foto, marca de agua, descripción, país Chile y 15 palabras clave publicados. Queda COPPA para Santiago.
- 2026-11-06 09:10: LANZAMIENTO PROGRAMADO. 7 videos renderizados (2 Shorts ~3 min y largos ~20 min de render cada uno) y programados por el piloto en Studio: Short sáb 11-07 13:00, largo dom 11-08 19:00, y las ranuras del dom 11-08, lun 11-09 (×2) y mié 11-11 (×2). Arreglos de la primera subida real: (1) `subir-studio.mjs` ahora detecta la página "Oops, you don't have permission" (la sesión del piloto estaba en otro canal de la cuenta tras las métricas de Línea Punteada) y cambia de canal por "Switch account" → youtube.com/account; la verificación exige el nombre del canal en la barra lateral, no solo el id en la URL; (2) descripción con fallback /eval + /tipear; (3) `tieneComposicion` buscaba la Miniatura solo en Root.tsx → el largo salía sin miniatura. Miniatura remaquetada (modo largo, 4 marcas en X, 180 px para etiquetas; sin leyenda en ranking). BLOQUEO: Studio exige verificación por teléfono para miniaturas personalizadas en este canal (pedido a Santiago, docs/SANTIAGO.md f); los 3 largos van con fotograma automático hasta entonces. Pendiente del largo en Studio (a mano): pausas publicitarias en los límites de capítulo (irrelevante hasta el YPP), pantalla final y comentario fijado.
- 2026-11-06 09:20: primera carátula hecha con GPT (skill `caratulas-con-gpt`, pedida vía la sesión de Línea Punteada; pedido → PNG en 4 min): `salida/caratulas/chile-corea-2.png` elegida para el largo Chile-Corea (texto más grande y sin ejes: lee mejor a 160 px que la miniatura de Remotion). Se pone cuando Santiago verifique el teléfono; luego A/B con la de Remotion (`salida/bandeja/2026-11-06-tesis-chile-corea-mini.png`) en "Probar y comparar". Para los otros largos, pedir carátula GPT el mismo día del render.
- 2026-11-07 (docs/marca): mascota en PROTOTIPO, pendiente de que Santiago apruebe la identidad: ardilla dorada con bufanda roja (ficha en docs/MASCOTA.md), hoja de 6 poses pedida a GPT (`scripts/mascota.mts pedir`), recorte a `public/mascota/<pose>.png`; SVG de reserva en `public/mascota/reserva/`. No aparece en producción hasta el visto bueno.
- 2026-11-07 04:10: **v2 visual del largo** (pedido de Santiago: "no estás aprovechando todas las herramientas"). Contrato con `visual` (foto Commons, mapa, iconos, ilustración) + `mascota` por escena; plantilla y pipeline hechos en una noche por 3 agentes; Chile-Corea v2 renderizado (25 min) y programado en la misma ranura (dom 11-08 19:00, `eTq0TBuEWIs`); la v1 `vQT5ObEGz5U` quedó privada con título "(versión anterior)". Argentina v2 y Irlanda v2 se reemplazan igual (lun y mié). Mascota "Nuez" (ardilla, bufanda roja) en prototipo con SVG de reserva; poses por GPT pedidas el 11-07 09:00. Pendiente: título del gráfico se corta en disposición dividida; lista de iconos deja medio cuadro vacío (usar dividido con el gráfico previo); ilustraciones por GPT (1 pedido/día) → mientras, caen al gráfico previo.


## 2026-11-07 (mañana) — tope del Short en palabras HABLADAS, mascota real, 2 Shorts más programados
- **Hecho:** los dos primeros Shorts generados por `generar-guiones.mts` (113 palabras crudas) duraron 67 s y luego 57–59 s: la voz lee
  "1990" como tres palabras y "%" como dos. **Decisión:** el contrato cuenta palabras habladas (`contarPalabrasHabladas`: token con
  dígitos = 3, "%" = 2) y el tope pasa a 85–120 habladas (≈ 0,40 s/palabra → ≤ 50 s). Con eso los dos quedaron en 49,4 s y 48,5 s a la
  primera. `docs/GUION.md` §4 lo explica al generador. Idea de la casa (años de sueldo) a la cola: no hay dataset con licencia.
- **Mascota:** hoja de poses de GPT en 4 min, 6 poses consistentes; `scripts/mascota.mts recortar` ahora usa Chromium (canvas) para dejar
  fondo transparente y sin rótulo. Entra en los renders nuevos; los 3 largos subidos llevan el SVG de reserva. La identidad la decide
  Santiago con `salida/pruebas/mascota-real-*.png`.
- **Studio:** Irlanda v2 reemplaza a la v1 (mié 11-11 19:00, `m_Lp1dgEsvA`; v1 privada). Shorts jue 11-12 `k8gTTX8R9Ao` (México-Chile
  consumo) y dom 11-15 `fHVOchMTSE0` (reservas de Bolivia) programados. Cadena del piloto con LP y Bolita por mensajes "PILOTO LIBRE".

## 2026-11-07 (noche) — ritmo medible: nada fijo ni vacío en pantalla, y la revisión deja de ser manual
- **Qué pasó:** Santiago vio el largo Chile-Corea v2 y marcó tarjetas ilegibles (1 s), una foto fija 26 s, una espera de 17 s antes de un
  gráfico, un texto flash y un cierre sin marcar. Todo coincidía con lo que un validador de tiempos habría detectado sin mirar el video.
- **Decisión:** las reglas de ritmo viven en código, no en la revisión. `problemasDeRitmo` bloquea en `preparar-tesis` (umbrales: espera ≤ 3 s,
  nada fijo > 12 s, gráfico estático ≤ 20 s, tarjetas ≥ 2,5 s + 0,3 s/palabra). Las enumeraciones habladas van a `iconos` o `versus` con ✗/✓, las
  cifras fuertes a `sellos`, los cambios grandes de país a `viaje` de mapa (≤ 2 por video), y el remate se funde a negro antes de "siguiente".
- **Cómo se prueba:** Chile-Corea v3 (misma voz, dirección visual nueva) subido PRIVADO para que Santiago lo compare con la v2 programada
  (dom 11-08 19:00, intacta). Si aprueba, las reglas pasan al generador y a los largos de Argentina e Irlanda.

## 2026-11-07 (noche, 2.ª ronda) — lo que Santiago vio en el v3 privado
- **Cifras:** es-MX lee "1.000" como "uno punto cero cero cero" (en México el punto es decimal). Toda cifra con separador de miles
  o decimal con coma va al servicio en palabras (`textoParaVoz` en `scripts/voz.mts`); los subtítulos siguen mostrando la cifra.
- **Preguntas planas:** medido con Jorge, las preguntas con "qué/cómo" bajan el tono al final como una afirmación (f0 final/cuerpo ≈ 0,8)
  y el servicio rechaza todo SSML. Decisión: la frase que termina en "?" se sintetiza aparte con tono +10 % y ritmo −3 %
  (`PROSODIA_PREGUNTA`). Voces que sí suben al final en la misma frase: es-CO-Gonzalo (1,13), es-AR-Tomás casi plano (0,94);
  cambiar de voz es identidad del canal → lo decide Santiago.
- **Parpadeo de tarjetas:** la tarjeta de capítulo aclaraba su fondo en los últimos 7 frames y dejaba ver el gráfico anterior
  apagado. Ahora tarjeta de título y de capítulo cortan limpio; la escena nueva entra con su animación.
- **Viaje de mapa sin línea:** el vuelo de cámara basta; la línea punteada parecía explicar un trayecto.
- **Primer gráfico:** el título dice la variable ("PIB por persona en 1960") y la etiqueta la explica en lenguaje llano.

- **2026-11-12 · Render en la nube (GitHub Actions):** `.github/workflows/producir.yml` (solo `workflow_dispatch`, sin secretos ni commits del bot) renderiza Shorts `grafico` (2,5 min) y largos `tesis` (12 min) y entrega el mp4 como artifact de 14 días; la subida sigue local hasta la auditoría de la API. Ver docs/OPERACION.md § "Producción en la nube".

- 2026-11-15 · **Carátula GPT obligatoria en todo largo (gate en el subidor).** Revisión de los largos: Panamericana (LP) salió sin miniatura (fotograma automático), Uruguay (NR) y Torneo (Bolita) con la miniatura de Remotion; solo Bushby y Chile-Corea tenían GPT, y porque una sesión la pidió a mano. Causa: el pedido GPT (skill `caratulas-con-gpt`) nunca estuvo cableado al flujo de largos; `preparar/diario` generan el still de Remotion como respaldo y los subidores aceptaban cualquier miniatura o ninguna, sin aviso que frenara. Arreglo: el subidor de largos por Studio (`herramientas/navegador/subir-studio*.mjs`) ahora FALLA si la `miniatura` del json no está en `salida/caratulas/` (donde se guarda la GPT revisada); escape consciente `CARATULA_REMOTION=1`. Flujo nuevo del largo: guion aprobado → pedido GPT (fórmula §2b de la skill, 2–4 palabras, sujeto nombrado) → revisión a ojo del PNG → `salida/caratulas/<id>.png` + `.prompt.txt` → ruta en `miniatura` del json → subir. Para cambiarla a un video ya subido: `scripts/miniatura.mts` (API) o `miniatura-studio.mjs` (NR).

## 2026-11-15 — Revisión de estrategia: MODO "SALVAR O CERRAR" (agente de estrategia; pedido de Santiago: "no crece")
- **Datos (Studio, piloto, 2026-11-15 00:00):** 3 subs, ~1.950 vistas. Shorts: 95,7 % de las vistas desde el feed, pero "se queda a ver"
  38/34/18/48/33/32/29 % (media 32,6 %; LP 71 %) → el feed los corta (646 → 3 vistas). Largos: Chile-Corea 1,6 K impresiones, CTR 2,7 %
  (carátula GPT), duración media 3:06 (30 %); Uruguay 1,3 K impresiones, CTR 1,0 % (miniatura Remotion), 3:47 (37 %). **Argentina e
  Irlanda (largos) y el Short Irlanda nunca se publicaron**: Draft desde el 11-09 aunque el lote dijo ✓.
- **Decisiones:** (1) cold open en la plantilla `grafico` (gráfico terminado en el frame 0, rebobina a 1,1 s; sin línea técnica; fuente
  desde 3 s); (2) GUION.md §4b + validador `chequeosGanchoShort`: primera frase ≤ 14 palabras sin "Según…"/jerga, rótulo ≤ 4 palabras,
  30–40 s, temas bolsillo → rivalidad con Chile/Argentina → contingente; (3) GUION.md §10: largo sin carátula GPT no se publica, título
  con Chile/Argentina o el espectador; (4) `subir-studio.mjs` BORRADOR=1 elige el borrador por título y actualiza `publicarEn`;
  Argentina rescatado a dom 15-11 19:00 e Irlanda a lun 23-11 19:00; (5) desde el 23-11, largos lun y jue 19:00 (2/semana).
- **Criterio de corte:** lun 2026-12-07 (control 11-30): Shorts nuevos con mediana ≥ 50 % "se queda" y 1 ≥ 1.500 vistas; largos con GPT
  CTR ≥ 3,5 % y ≥ 400 vistas a 7 d; ≥ 40 subs. 0–1 de 3 → recomendar a Santiago pausar NR y pasar el cupo a Línea Punteada.
- Proyección honesta: a ~36 vistas de largo/día no hay YPP en 12 meses; hace falta ×30 en vistas por largo. Resumen para producción:
  `/home/santiago/projects/yt/_propuestas/nr-estrategia-2026-11-15.md`.

## 2026-11-18 (noche) — Solo largos, molde de los canales nuevos, arranque con escena, reparto con EC (diagnóstico de virales)
- **Base:** `/home/santiago/projects/yt/_propuestas/2026-11-18-diagnostico-virales.md` §4, aprobado por Santiago ("si choca con lo
  mío, gana lo que tenga evidencias… yo solo quiero ver buenos resultados"). Tres canales nacidos en oct-2026 con nuestro formato
  largo crecen (Fortune of Nations ES mediana 71 K, Borderline Billions 41 K, Curiosito 13 K y 347 K con nuestro mismo tema de
  Argentina); ninguno sube Shorts. Nuestros Shorts: mediana 166, 31–39 % "se queda" tras 2 rediseños.
- **(1) Solo largos desde el lun 23-11** (lun y jue 19:00). `contenido/calendario.json` → `shortsActivos: false`, `minimoBacklog` 4
  (solo cuentan los `tesis`); `diario.mts` no renderiza ni genera `grafico` salvo `--n K`; `estado.mts` deja de pedir Shorts.
  Los Shorts ya programados (hasta el Short Irlanda `8JBkI1LW1B4`, lun 23-11 13:00) se quedan.
- **Corte del 07-12 reescrito en largos** (ESTRATEGIA §00): CTR ≥ 4,5 % e impresiones ≥ 1.500 a 7 d en 3 de 4 largos (20-11 → 30-11),
  retención a 30 s ≥ 60 % (mediana), ≥ 40 subs. 0–1 de 4 → recomendar pausa a Santiago. Los criterios de Shorts quedan derogados.
- **(2) Molde de título y carátula** → `GUION.md` §10b + `docs/PEDIDO-CARATULA-MOLDE.md` (2 siluetas de mapa oro/gris + "¿POR QUÉ?").
- **(3) Arranque con escena** → `GUION.md` §3b + `chequeosArranqueLargo` en `generar-guiones.mts` (gancho sin gráfico, con año y
  nombre propio; sin PIB/per cápita/Maddison/capítulos/gráficos/fuentes en gancho, promesa, rótulo ni cabecera). Los 4 `tesis`
  viejos del backlog no lo pasan (esperado: no se re-renderizan los ya subidos; el untracked `tesis-chile-era-mas-pobre-que-mexico`
  repite el tema de México y no debe producirse sin reescribir el arranque).
- **(5) Reparto con Entender Chile:** NR = comparaciones entre países (LatAm/mundo); EC = solo Chile. NR deja los temas
  exclusivamente chilenos (`GUION.md` §1).
- **(4) Retitulados por API** (`scripts/titulo.mts`, conserva descripción, tags, categoría, idiomas y `publishAt`; para revertir:
  `npx tsx scripts/titulo.mts <id> "<título anterior>" --aplicar`):

| id | Publica | Título anterior | Título nuevo |
|---|---|---|---|
| `PpkBOxDMuLg` | vie 20-11 19:00 | Venezuela doblaba a España en 1960. En 2022, ni un sexto | Venezuela era más rica que España. ¿Qué pasó? |
| `3m2VqXoQIO0` | lun 23-11 19:00 | Irlanda creció un 25 % en un año. Su gente, un 2 % | ¿Por qué Irlanda creció 25 % en un año y su gente no? |
| `BQNaK5R-yrk` | público (CTR 2,2 %) | Argentina era más rica que Alemania. ¿Qué pasó después? | ¿Por qué Argentina dejó de ser rica? 1895 vs hoy |
| `JBZm6fouVPM` | público (CTR 1,0 %) | ¿Por qué Uruguay es el país más caro de Sudamérica? | ¿Por qué Uruguay es tan caro? |
| `419I0beU4SA` | público desde 18-11 19:00 | México producía 29 % más que Chile en 1994. Ya no | México era más rico que Chile. ¿Qué pasó? |

  Sin cambio: Chile-Corea `K5ma4A5VFj8` (ya tiene el molde "A era más rico que B. ¿Qué pasó?") y Panamá `vRrVLHRROnA` (CTR 6,5 %).
  Carátulas: Venezuela e Irlanda conservan su GPT (pantalla partida, el estilo de Panamá); se pidió a GPT la carátula molde de
  Argentina (2 siluetas "1895" oro vs "HOY" gris + "¿QUÉ PASÓ?") como primera prueba del molde puro.
- 2026-11-19 (madrugada): carátula molde de Argentina (GPT, 2 siluetas "1895" oro vs "HOY" gris + "¿QUÉ PASÓ?") llegó y se revisó a ojo (textos exactos, forma del país correcta, una sola imagen); puesta por API en `BQNaK5R-yrk` (`salida/caratulas/argentina-molde.png`). La anterior (`argentina-v2.jpg`, CTR 2,2 %) queda para revertir. Medir CTR a 7 días (25-11).

- 2026-11-19 · **Largo del jue 26-11 = "¿Por qué Nueva Zelanda se hizo rica y Chile no?" (`n8fV62smf04`), no GTA 6.** Al jue 19-11 14:00 Take-Two no había publicado cifras oficiales de ventas (solo "preventas sin precedentes" sin unidades; lo demás son estimaciones o rumores), y la regla de contingencia exigía cifras oficiales. Guion con el generador (3.er intento), `verificar-cifras` ✓, ritmo ✓, revisor independiente ronda 1 Verdad 4 → 4 correcciones → ronda 2 aprobado 4,57. Carátula GPT del molde (dos mapas + ¿POR QUÉ?). Render en la nube (run 44581244730, 12 min, 10:31). Studio lo dejó sin `publishAt` (el Draft silencioso de siempre) → puesto por API con `reprogramar.mts` y verificado. Gotcha: el artifact de `producir.yml` trae el guion promovido con el MISMO nombre que el json de bandeja (`cp` lo pisa): el json de bandeja se rehízo local con `preparar-tesis` (51 s, mismos 18.942 frames) para recuperar capítulos y créditos de fotos.

## 2026-11-25 — Vuelve el Short diario (revierte "solo largos" del 18-11; orden de Santiago)
- **Cita de Santiago:** "en números no tiene shorts, por eso paró el crecimiento de suscriptores. Todos los canales deben tener shorts
  para los suscriptores y largos para las horas. Corrijamos eso."
- **Datos al decidir (métricas 2026-11-19, las últimas tomadas):** 5 subs; 2.939 vistas = 2.315 de Shorts (79 %) + 624 de largos. Shorts
  con 21–249 vistas en su mayoría y 31–39 % "se queda a ver" (media 32,6 % el 15-11; LP 71 %). Último Short programado: mar 24-11.
- **Decisión:** Short diario 13:00 desde el jue 26-11 + largos lun y jue 19:00. Los días de largo, Short TRÁILER del mismo tema
  (`enlaceLargo`, cierre que remite al largo, related video → largo); los otros días, Short de dato de comparación entre países con el
  gancho §4b y la fórmula directa de LP (GUION.md §4c). `calendario.json`: `shortsActivos: true`, `minimoBacklog: 6`.
- **Medición:** criterios del corte del 07-12 en largos sin cambio + (e) Shorts del 26-11 al 06-12: subs por 1.000 vistas de Shorts ≥ 2 y
  mediana "se queda" ≥ 50 % (ESTRATEGIA §000). Si (e) falla, se rediseña el Short, no se apaga.
- **Limpieza:** los 10 guiones del backlog que ya estaban publicados (7 Shorts del 16→22-11 y 3 largos) y el de Nueva Zelanda (programado)
  pasaron a `contenido/guiones/` con su fecha de render: el backlog quedó sin falsos "sin asignar". `tesis-chile-era-mas-pobre-que-mexico-en-1994`
  sigue fuera (repite tema).
- `generar-guiones.mts --derivar-de` ahora acepta `--tema` (pedido del tráiler).


## 2026-11-26 — Largo candidato a viral: Haití vs República Dominicana (pieza escrita a mano, fuera del generador)
- **Por qué este tema:** es el de mayor demanda medida del nicho (Mapas Mudos 1,62 M como video n.º 1; Geo Relatos 82 K con 12 Shorts previos).
  Ángulo propio: en 1954 Haití iba adelante (Maddison) y el gráfico `anios` (12 vs 35 años de caída de 64). Detalle en
  `/home/santiago/projects/yt/_propuestas/2026-11-26-viral-numeros-rojos.md`.
- **Excepciones a GUION.md solo para esta pieza** (pedido de Santiago: "que no se sienta nada de IA, muy humano"): narrador en primera persona
  con dudas y opiniones marcadas; remate con dato en vez de espejo; sin índice anunciado; fotos a sangre. No inventa experiencias personales.
- **Plantilla v4** (compatible hacia atrás): `relato`, `gancho.visuales`, `promesaVisual`, `archivo`/`sangrado` en fotos, gráfico `anios`,
  cifra `cuenta`. El generador puede usarlas; las reglas viejas siguen valiendo.
- **Voz:** Edge. La voz diseñada Qwen3 no fue claramente mejor en lo medible (deriva de tono 10–26 % entre frases; Edge 6,5 %).
- **Estado:** largo y tráiler renderizados, PRIVADOS SIN FECHA (o por subir: `salida/tmp/subir-haiti.sh`). Canal y fecha los decide Santiago.
- **Medición propuesta:** 48 h: impresiones ≥ 1.500, CTR ≥ 5 %, sigue a los 30 s ≥ 70 %. A 7 días: ≥ 5.000 vistas = repetir la fórmula;
  < 500 con < 1.000 impresiones = el problema es el canal (probar el mismo archivo en un canal nuevo de solo largos).

## 2026-11-30 (noche) — Haití sale en NR el sáb 05-12; mínimo de permanencia por imagen; el estilo Haití es el molde
- **Qué pasó:** Santiago vio el borrador privado (`l-hAd_pfL_Q`): "lo encontré muy bueno, solo un detalle, hay imágenes que pasan muy
  rápido, debería tener un mínimo". Medido en el plan y con detección de cortes en el mp4: ninguna imagen bajaba de 3,2 s, pero las
  más cortas (gancho: pelota 4,6 s, foto "Santo Domingo" 3,2 s; Punta Cana 4,8 s antes de su gráfico) son las que se sienten relámpago.
- **Decisión 1 (regla nueva, pedida por Santiago):** mínimo en pantalla **foto/ilustración 5 s** (lectura del pie + 2 s si es largo),
  **mapa 4 s**, **iconos/versus 4 s**. Vive en `problemasDeRitmo` (2b real, 2c estimado para el gancho) → bloquea en `preparar-tesis` y en
  el generador; regla 10 de `docs/GUION.md` §7c. Si no cabe, se fusiona o se quita una imagen o la escena pasa a `dividido`; nunca se estira
  la voz. Los 5 largos anteriores con props locales pasan la regla sin cambios (no es una regla que ahogue al generador).
- **Haití v2:** gancho de 5 a 3 imágenes (pelota 9,8 s → mapa de la isla con ambas capitales 8 s → Puerto Príncipe 5,8 s; fuera el mapa
  solo-Haití y la foto de Santo Domingo), Punta Cana en `dividido` (la foto acompaña todo el gráfico de visitantes). Misma voz, mismo texto,
  misma duración (11:30). De paso: gráfico `anios` elige 2–4 renglones según el cuadro más grande (16 por renglón: cuadros ~2× más grandes;
  era el "gráfico de años chico") y el remate usa renglones parejos (`text-wrap: balance`; "64." quedaba huérfano). Re-render en la nube.
- **Decisión 2 (fecha):** Haití sale en NR el **sáb 05-12 19:00** y su tráiler (`EPyqg1wKfSc`, sin fotos: sin re-render) a las **11:00**
  (el Short de Portugal sigue a las 13:00). El borrador viejo queda privado como "(versión anterior)".
- **Decisión 3 (molde):** si Haití funciona (umbrales de la entrada del 26-11: 48 h impresiones ≥ 1.500 y CTR ≥ 5 %; 7 días ≥ 5.000 vistas),
  el **estilo Haití** —narrador en primera persona que pone explicaciones a prueba, tema con demanda probada en el nicho— es el molde de
  los largos siguientes. Lectura: sáb 12-12.
- **Resultado:** v2 renderizada en la nube (run `46564272894`, id `2026-11-30-tesis-haiti-republica-dominicana`, 11:30), revisada entera
  con hoja de contacto (cada 10 s + gancho cada 1,5 s). Subida por Studio: `T1eBkqA59N4`, publishAt `2026-12-05T22:00:00Z` (puesto por API:
  Studio lo dejó sin fecha), carátula GPT, categoría Educación, capítulos en la descripción. Tráiler `EPyqg1wKfSc` (título sin "· PRUEBA
  PRIVADA") publishAt `2026-12-05T14:00:00Z`. Borrador viejo `l-hAd_pfL_Q` privado con "(versión anterior)".
- **Hallazgo:** la descripción que arma el pipeline pasaba de 5.000 bytes (6.053: créditos de 21 fotos con URL de licencia y de Commons);
  YouTube la corta o la rechaza. Se compactó a mano (3.855 bytes: URL solo para las CC BY/BY-SA). Pendiente: que el diario la compacte solo.


## 2026-12-07 — Corte del 07-12: NR no cumple ningún criterio · propuesta de pausa (decide Santiago) · semana 07→13 producida en la nube
- **Contexto:** sin sesión desde el 01-12; el ritual del jue 03 no corrió y la semana 07→13 estaba vacía. Se produjo entera en una noche
  (2 largos + 7 Shorts), todo renderizado en GitHub Actions.
- **Lectura de Haití** (`T1eBkqA59N4`, sáb 05 19:00; Studio, "Since published", 07-12 01:13): **703 impresiones · CTR 2,1 % · 27 vistas ·
  duración media 3:38 (31 %) · 0 subs**. Umbral de 48 h (≥ 1.500 impresiones y CTR ≥ 5 %): **no cumple**. Tráfico: 74 % "sugeridos"
  (al lado de videos de RD/Haití de otros canales), 18,5 % búsqueda. Perú–Argentina (`GPI5h-uw66M`, jue 03): **8 impresiones, 2 vistas**
  en 3 días; su tráiler `Lhk4vEHPttE` hizo 463 vistas y no empujó al largo.
- **Corte (ESTRATEGIA §00 y §000):** (a) CTR de largos 28 d = **2,9 %** (meta ≥ 4,5 % / ≥ 3,5 %) ✗ · (b) impresiones: Haití 703 y Perú–Arg 8
  (meta ≥ 1.500) ✗ · (c) retención a 30 s: solo hay dato de México (79 %), Haití se queda en 31 % de duración media; no medible en 3 de 4 ·
  (d) **12 suscriptores** (meta ≥ 40) ✗ · (e) Shorts 28 d: "se queda a ver" **43,5 %** (meta ≥ 50 %) ✗; subs por 1.000 vistas de Shorts
  ≈ **1,0** (+8 / 8,0 K; meta ≥ 2) ✗; un Short ≥ 1.500 vistas (Perú inflación 1,5 K) ✓. Canal: 9.657 vistas totales, 59,6 h en 28 d.
- **Decisión pendiente de Santiago (no se ejecuta sin él):** por la regla de §0/§00, con 0–1 de 3 se **propone pausar NR** (queda publicado,
  sin borrar nada) y pasar su cupo a Línea Punteada. Mientras no decida, el canal sigue con la semana ya programada (no quedan ranuras vacías).
- **Semana 07→13:** lun 07 largo Uruguay–Paraguay (respaldo del 27-11, revisor ronda 3 aprobado con 1 cambio aplicado; no es molde Haití,
  se eligió para llegar hoy); jue 10 largo **Ecuador vs Perú (dólar vs sol) en molde Haití** (par con demanda medida: 125 K en el nicho);
  tráileres los días de largo; Shorts DATO de pares no hechos con cruce claro (Guyana–Chile, México–Polonia, Bolivia–Vietnam,
  Dominicana–Brasil, Costa Rica–México). Todos con revisor independiente Opus (los 9 "aprobaría con cambios"; aplicados). Lección del
  revisor: en Shorts de PIB por persona, el título debe decir "un guyanés/un mexicano", no "Guyana/México produce" (4 de 6 lo tenían mal).
- **Plantilla `grafico`:** el rótulo ya no se arrastra a un gráfico distinto (quedaba "2003"/"2016" sobre el gráfico de exportaciones) y la
  etiqueta final de la línea usa nombre corto si no cabe ("Dominicana"). Polonia, Costa Rica y Dominicana re-renderizados.
- **Operación:** `producir.yml` admite UN run pendiente (un 2.º dispatch cancela el pendiente) → cola serial `salida/tmp/cola-nube.sh`.
  El cambio de canal desde una URL de canal falla si otro agente dejó el piloto en otro canal → `herramientas/navegador/canal-raiz.mjs`
  (entra por la raíz de Studio y usa Switch account) dentro del mismo `flock` que la subida. Studio deja los largos sin fecha → publishAt por API
  (`scripts/reprogramar.mts --aplicar`). Pedidos de carátula hechos de noche: Entender Chile ya no tiene cadena de madrugada (llegaron en ~10 min).

## 2026-12-13 — Ecuador–Perú se hizo viral: la pausa se anula; diagnóstico y semana 14→20

- **Lo que pasó:** `hRv0THGMPk4` "Ecuador adoptó el dólar y Perú no. ¿Quién ganó?" (jue 10, 19:00) tiene **43,1 K vistas, 167,8 K
  impresiones, CTR 5,5 %, duración media 5:49 (48 %), +51 subs** en 3 días (Studio, dom 13 22:20). 27,8 K vistas en las últimas 48 h, todavía subiendo.
  El canal pasó de 12 a ~70 subs. Uruguay–Paraguay `1z-GqyVu2-0`, mismo molde y misma semana: 210 impresiones, CTR 2,9 %, 13 vistas.
  **La propuesta de pausar NR del 07-12 queda anulada.**
- **De dónde viene el tráfico:** Browse 84,6 % y Suggested 13,5 %; búsqueda solo 0,2 %; notificaciones 0.
  - Público: **Perú 77 %**, EE. UU. 9 %, España 2 %; 99 % espectadores nuevos; grupo principal hombres de 55–64.
  - Lo sugieren videos del cúmulo "orgullo peruano": "Chilenos le piden a experto que explique por qué Perú los está pasando en puertos y economía",
    los F-16 de Perú, el panetón peruano.
  - A Uruguay–Paraguay lo sugirieron videos sin relación (jubilarse en la playa, una Nissan Navara).
- **Qué los separa:**
  1. **Tema:** el video le habla a un público grande y activo en YouTube (Perú, 34 M) que sale bien parado. Uruguay y Paraguay son públicos chicos,
     y en Haití–RD ningún público sale bien parado.
  2. **Título:** "X hizo [decisión concreta] y Y no. ¿Quién ganó?" plantea un partido entre vecinos. "¿Por qué X se hizo rico y Y no?" y
     "¿Qué pasó?" suenan a clase.
  3. **Carátula:** dos rivales iguales; la moneda como protagonista (DÓLAR verde vs SOL dorado); "¿QUIÉN GANÓ?".
  4. **Primeros 30 s:** no explican la diferencia, porque los dos videos usan el molde Haití. La diferencia ocurre antes del clic.
- **Comentarios (25 hilos, casi todos peruanos):** elogian al BCRP y a Julio Velarde (hilo más votado, 20 likes) y discuten si las privatizaciones
  de Fujimori explican el crecimiento (19 likes, 8 respuestas). También aparecen la soberanía monetaria, el dólar MUC de los 80 y
  "Ecuador está más desarrollado fuera de Lima" (10 respuestas).
  - Piden: comparar las decisiones de un gobierno peruano con las de un vecino.
  - Respondido con fuente: quién dio la autonomía al BCRP (DL 26123 de 1992 y art. 84 de la Constitución de 1993).
  - El comentario fijado del canal y la pantalla final (Suscribirse + "Best for viewer") están puestos.
- **Decisión:** dos largos hermanos con el eje andino y el mismo título:
  - jue 17 19:00 "Perú abrió su economía y Bolivia nacionalizó. ¿Quién ganó?"
  - dom 20 19:00 "Perú vendió sus empresas y Chile se quedó con Codelco. ¿Quién ganó?"
  - Premisa exacta: Chile privatizó mucho en los 80 y mantuvo Codelco.
  - Cuidados (del coordinador): la conclusión la mandan los datos aunque Perú pierda; nada de orgullo nacional ni de burla al vecino; la crisis de
    dólares de Bolivia se muestra con fuente oficial fechada (BCB/INE).
  - Perú–Argentina `GPI5h-uw66M` (03-12) no se repite: se empuja como Related video de los Shorts.
- **Shorts 13:00:** derivados de Ecuador–Perú y de los dos largos, cada uno con Related video a su largo. Si no hay calidad, la ranura queda vacía.

## 2026-12-15 — Perú–Bolivia se adelanta a HOY mar 15 19:00 con título y carátula de gas (orden de Santiago vía coordinador)
- **Por qué:** el viral Ecuador–Perú `hRv0THGMPk4` va en 55,9 K vistas a 500–700/h y 82 subs. Hay que poner un largo hermano mientras el algoritmo todavía empuja el canal (`_propuestas/2026-12-15-investigacion-largos.md`). Sin re-render.
- **Título:** "Bolivia nacionalizó el gas y Perú no. ¿Quién ganó?", con la misma estructura que el viral. Lo comprobé contra el guion:
  - El gas es el eje del capítulo 2.
  - El gancho lo dice a los ~12 s ("soldados entran a los campos de gas", DS 28701 del 1-V-2006).
  - "Perú no" es exacto: Camisea opera por contrato de licencia con un consorcio privado, y la nacionalización de 1968 fue del petróleo (IPC), no del gas. El video no habla del gas peruano. La promesa que sí cumple es la de comparar los dos rumbos.
- **Carátula:** GPT nueva `salida/caratulas/bolivia-gas.png`, con el molde de Ecuador–Perú: BOLIVIA/ESTADO a la izquierda, PERÚ/PRIVADO a la derecha y la llama de gas al centro. La comparé a 160 px con la anterior (peru-bolivia.png) y con la del viral, y gana porque la llama azul se ve sola y las 4 etiquetas se leen. La puse por API y la releí desde ytimg.
- **Descripción:** la primera línea lleva la pregunta y el enlace al viral, y siguen los capítulos.
- **Movimientos:**
  - El tráiler `GHKEowWs0_A` pasa a mar 15 13:00. Dice "video largo de hoy", así que sigue siendo verdad.
  - El Short `BYvpBTIjuCQ` pasa al jue 17 13:00.
  - Jue 17 19:00 queda para rehacer Perú–Chile.
- **Tras el estreno** (`salida/tmp/tras-estreno.sh`):
  - comentario con pregunta, fijado;
  - enlace en la descripción y en el comentario fijado del viral;
  - el elemento de video de la pantalla final del viral pasa de "Best for viewer" a este largo (`herramientas/navegador/pantalla-final-video.mjs`, nuevo);
  - Related video de los 3 Shorts de Bolivia.
- **Reemplazo con Camisea (15-12, 09:15):** el título promete "y Perú no" y el video no hablaba del gas peruano. Se agregaron dos escenas en el cap. 2 y, en el gancho, los dos caminos del gas:
  - Camisea opera con licencia privada (DS 021-2000-EM), produce desde agosto de 2004 (DS 107-2004-EF), y el Estado cobra regalías y parte vuelve a Cusco como canon.
  - Lo incómodo: el Gasoducto Sur, firmado en 2014, perdió la concesión en 2017, y en 2025 el Estado seguía pagando la custodia (DU 007-2025).
  - El revisor lo aprobó en ronda 2 (4,43, V5). El nuevo video es `3zvq8JBgSpM` (19:00, verificado); `3AvxhLm01zQ` quedó privado sin fecha "(versión anterior)", sin borrar.
- **Lectura 18-12 00:20 (Studio):**
  - **Bolivia gas `3zvq8JBgSpM`, a 53 h:**
    - Alcance: 8,8 K vistas, 26,8 K impresiones, CTR 7,1 %.
    - Retención: duración media 5:30 (47 %); 74,5 % sigue a los 30 s.
    - Fuentes: 89 % Explorar (Browse); sugeridos 8 %, de ellos 13,8 % desde el viral.
    - Público y resultado: 78 % Perú, +12 subs.
    - El salto de ~700 a 8 K (16–17-12) lo hizo Explorar: el CTR le gana al viral y la retención lo iguala.
  - **Viral `hRv0THGMPk4`:**
    - Alcance: 310 K impresiones, CTR 5,2 %, 72 K vistas.
    - Retención: duración media 5:53 (49 %); 76,5 % a los 30 s.
    - Fuentes: 82 % Explorar.
    - A las 48 h ya llevaba ~31 K. Bolivia rinde menos por volumen de impresiones, no por paquete ni retención. Explorar lo empujó más tarde y menos; el tema "dólar" es más amplio que "gas"; Bolivia pesa poco en la audiencia, que es peruana en un 78 %.
  - **Perú–Chile `OeKE1atx34Y`, a 5 h:** 16 impresiones y 12 vistas, todavía sin prueba de Explorar. No se toca el título. Se le puso la carátula GPT, que ya estaba lista. Se vuelve a leer a 48 h.
  - **Implicancia:** se mantiene el molde "X hizo… y Y no. ¿Quién ganó?" con Perú de protagonista. Explorar tarda 1–2 días en probar cada largo.

## 2026-12-22 — Suscriptores primero: pedido con la voz, títulos rotados, 3 Shorts por semana (sesión principal; informe `yt/_propuestas/2026-12-22-nr.md`)
**1. Pedido de suscripción con la voz en los largos** (`docs/GUION.md` §3c, `docs/CRITERIOS-GUION.md`, `scripts/generar-guiones.mts`).
- **Motivo:** ninguno de los 26 largos lo pedía; el canal convierte 1,2–1,4 subs por 1.000 vistas y sus pares 4,6–5,3.
- **Umbral:** ≥ 3 subs/1.000 vistas en los largos que lo lleven, leído a 7 días de cada uno. Con pocas vistas el dato no decide: sumar largos.
- **Revertir:** `git apply -R` de `yt/_propuestas/2026-12-22-nr-suscripcion.patch` (GUION.md §1 y §10b tienen cambios posteriores: revisar a mano).

**2. Títulos de piezas aún no publicadas:** "¿Quién ganó?" en no más de 1 de cada 3 piezas de la semana.
- **Motivo:** iba en 7 de 9. En nuestros datos el molde no está agotado (72.146, 16.416 y 42 vistas), pero repetirlo así parece plantilla.
- **Umbral:** comparar a 7 días la mediana de vistas de estos Shorts con la de los 14 días previos; si cae > 25 %, vuelve el molde.
- **Revertir:** por API con `salida/metricas/2026-12-22/titulos-antes.json`. Los textos que se ven dentro del video no cambiaron.

| Video | Ranura | Antes | Después |
|---|---|---|---|
| `jO8QeGZA2tw` | mar 22 13:00 | Bolivia fijó el dólar y Paraguay no. ¿Quién ganó? | Bolivia fijó el dólar y Paraguay no. ¿Y los precios? |
| `DmrGCoZK9M4` | jue 24 13:00 | México duplicó su sueldo mínimo. ¿Y Perú? ¿Quién ganó? | México duplicó su sueldo mínimo. ¿Y Perú? |
| `HsLFgqCSMVY` | vie 25 13:00 | Paraguay cobra 10 % a empresas; Perú, 29,5 %. ¿Quién ganó? | Paraguay cobra 10 % a las empresas. Perú, casi el triple |
| `xMnLjQcJo30` | sáb 26 13:00 | Costa Rica abolió su ejército y Perú no. ¿Quién ganó? | Costa Rica no tiene ejército. ¿Vive mejor que Perú? |
| `KopmjK97L9I` | lun 28 13:00 | Argentina le puso cepo al dólar y Perú no. ¿Quién ganó? | Argentina le puso cepo al dólar. ¿Le fue mejor que a Perú? |

Se conservan: México–Perú (jue 24 19:00) y, mientras siga en su ranura, `mO2HLdppeXU` (dom 27 19:00). Con el del lun 21, ya público, son 3 de 9.

**3. No editar un video mientras YouTube lo está repartiendo** (título, miniatura, descripción, comentario fijado, pantalla final).
- **Motivo:** Ecuador–Perú pasó de 2.589 vistas el 17-12 a 53 el 18, tras ediciones del 17/18-12. Es coincidencia en el tiempo, **no hay prueba de causa**:
  ya bajaba desde el 14-12. Todo eso se deja listo antes de publicar. Excepción: un error de hecho o un problema de derechos.

**4. Shorts: 3 por semana (lun, mié, vie 13:00) desde el 28-12**, en vez de diario. El cupo va a los largos. Lo ya programado no se toca.
- **Motivo:** 13 subs en 13.702 vistas de Shorts (0,95 por 1.000); el enlace Short → largo dio 1 vista en 28 días.
- **Cambia la orden de Santiago del 25-11** (Short diario); la sesión principal se lo cuenta por correo. El canal sigue teniendo Shorts.
- **Revisión el 2027-01-12:** si los subs por semana caen > 25 % respecto de las dos semanas previas, sin otra causa, vuelve el diario.
- **Revertir:** `contenido/calendario.json` (`dias` [0..6]) y `prompts/ritual-jueves.md` §2.

**5. Venezuela–Perú con pedido de suscripción (v3): NO sale; el dom 27 19:00 va `mO2HLdppeXU`, sin cambios.**
- Revisor independiente: ronda 1, 4,12; ronda 2, 4,25 con Verdad 4 (umbral 4,3 y Verdad 5). Por `CRITERIOS-GUION.md` §3 no se produce, y una ronda 3 pide no tener
  bloqueantes (`prompts/ritual-jueves.md` §4).
- Los dos cambios obligatorios ya están aplicados en `contenido/reserva/tesis-venezuela-peru-precios-v3.json`, **sin aprobar**. Veredictos en
  `salida/revisiones/guiones/tesis-venezuela-peru-precios-v3*.json`. El primer largo con el pedido será el del jue 31-12.
- Aprendizaje: Venezuela y Perú no comparten frontera. "Vecinos" se dice solo si lo son; el `siguiente` de `mO2HLdppeXU` lo da a entender.

## 2026-12-27 (noche) — Semana 28-12→03-01: TLC reparado, excepción puntual de 3.ª ronda y fotos fijadas

- **Excepción puntual (la decidió la sesión principal, no cambia la regla):** el largo del dom 03-01 "Argentina cerró el dólar y Perú lo soltó" no aprobó
  las rondas 1 (4,25) ni 2 (4,25, fallaban B5 y Verdad). `CRITERIOS-GUION.md` §3 manda descartarlo. Se autorizó una 3.ª ronda por la regla de Santiago
  "nunca un canal sin largos" y porque el fallo estaba acotado a un párrafo con arreglo exacto (más una metáfora). Condiciones: el dato del cepo de 2019
  verificado en fuente primaria, revisor nuevo que no conoce los puntajes, y se produce solo si aprueba sin bloqueantes. Si no aprueba: reserva y otro tema.
- **El largo del jue 31 (TLC) falló en la nube por fotos, no por texto:** Commons respondió vacío o 429 a 4 búsquedas y tres escenas quedaron más de 12 s sin
  imagen. El ritual lo había probado con fotos supuestas. Ahora cada foto lleva `archivo` ("File:…") y `scripts/lib/imagenes.mts` reintenta. **Regla práctica:
  correr `preparar-tesis` con fotos reales antes de aprobar, y mirar las fotos** (una búsqueda de "US dollar banknotes" trajo un billete confederado).
- **Tema del dom 03:** nace de los dos virales (el otro país toma la decisión fuerte y Perú es el "no") y del pedido del público sobre el dólar.
- **Resultado:** la 3.ª ronda aprobó (4,38, Verdad 5, sin bloqueantes; `tesis-argentina-peru-dolar-r3.json`). Después solo se quitó una foto (un mercado con cartel "CLAUSURADO"), como recomendó el revisor.

# Revisión 2026-12-14 — En Números Rojos (agente de producción)

## Detectado
- Ecuador–Perú `hRv0THGMPk4` se hizo viral: 43,1 K vistas, 167,8 K impresiones, CTR 5,5 %, +51 subs en 3 días. Browse 84,6 %, público de **Perú 77 %**,
  y lo sugieren videos de "orgullo peruano" (por ejemplo, Perú vs Chile en puertos y economía). Uruguay–Paraguay, con el mismo molde: 210 impresiones.
- Lo que hizo la diferencia ocurrió antes del clic: un tema que deja bien parado a un público grande, título de partido entre vecinos ("¿Quién ganó?")
  y carátula de rivales parejos. En los comentarios se pide hablar del BCRP, de Velarde y de las privatizaciones de Fujimori.
- La nube rechazó el largo Perú–Bolivia por una foto que estaba 2,8 s en el gancho (preparar-tesis valida mejor que `--revisar`).

## Mejorado
- La pausa de NR quedó anulada. Semana 14→20 con eje andino:
  - Largos Perú–Bolivia (jue 17) y Perú–Chile/Codelco (dom 20).
  - Dos Shorts derivados del viral y cuatro Shorts de los largos nuevos, cada uno con Related video a su largo.
- Revisor independiente en todo: los 8 guiones pasaron en ronda 2. Errores que corrigió la ronda 1:
  - Fecha de separación de las series PPA.
  - Reservas netas comparadas con reservas totales sin decirlo.
  - Inversión extranjera "en los noventa".
  - Fecha de la Ley Reservada.
  - "Chile no privatizó".
- Respondida con fuente oficial la pregunta del público sobre el BCRP (DL 26123 y Constitución de 1993, art. 84).

## Herramientas exploradas
- Lectura de Studio por video: `tab-reach_viewers` y `tab-audience` (lifetime). Muestran fuentes de tráfico, el contenido que sugiere el video y la geografía.
- Pantalla final leída desde `ytInitialPlayerResponse.endscreen` en la página del video. Es más fiable que el editor de Studio.

## Agregado
- `salida/tmp/largos-auto.sh`: espera el render, lo baja, pone la carátula, sube bajo flock, fija publishAt y lo verifica.
- `salida/tmp/short-auto.sh`: lo mismo para Shorts, con hoja de contacto.
- `salida/tmp/tras-estreno.sh` + `enlazar-viral.mts`: tras el estreno ponen el Related video y el enlace en la descripción y en el comentario fijado.
- `salida/tmp/comentarios.mts` y `responder.mts`: leer y responder comentarios por API.
- `contenido/fuentes-guion/`: los generadores Python de los largos, versionados.

## Pendiente
- Mié 16 vacía.
- Verificar los ids de jue 17 13:00, vie 18, sáb 19 y dom 20 13:00 (subidas en curso).
- Semana 21→27: seguir el eje andino (Perú–Colombia, Ecuador–Colombia), con la conclusión según los datos.

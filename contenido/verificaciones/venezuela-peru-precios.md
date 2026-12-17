# Verificación: Venezuela–Perú, controles de precios (largo + tráiler)

Guiones: `contenido/guiones/2026-12-17-tesis-venezuela-peru-precios.json` (dom 27-12-2026 19:00) y
`contenido/guiones/2026-12-17-grafico-venezuela-peru-trailer.json` (dom 27-12-2026 13:00).
Verificado con WebSearch el 17-12-2026 (la red bloquea las fuentes por curl; los fragmentos salen de los resultados).

## Decisión sobre los datos
- **Producción por persona: Maddison 2023 (OWID), no WDI.** La serie WDI `NY.GDP.PCAP.KD` de Venezuela trae valores hasta 2025,
  pero en el mismo caché varias series venezolanas de cuentas nacionales salen rellenas con 0 entre 1991 y 2008
  (`NE.EXP.GNFS.ZS`, `NE.GDI.TOTL.ZS`) y `NY.GDP.PCAP.PP.KD` está vacía para VEN; no pude leer la nota de país de WDI.
  Por prudencia, toda comparación de nivel VEN–PER usa Maddison (1980–2022). WDI solo entra para crecimiento anual de
  1989 y 1991 (`NY.GDP.PCAP.KD.ZG`), años con serie original.
- **Inflación de Venezuela: sin número.** `FP.CPI.TOTL.ZG` VEN termina en 2016; el BCV publicó en mayo de 2019 un 130.060 %
  para 2018, pero no encontré la página del BCV con esa cifra (solo prensa), así que la voz dice "hiperinflación" sin número.
- **Migración: sin número.** Las cifras de venezolanos en Perú no coinciden entre fuentes (ACNUR 530.369 a jun-2025;
  R4V/Bloomberg 1.662.889); la voz usa solo el orden (Perú 2.º, Colombia 1.º, según R4V) y la caída de población de WDI.

## Afirmaciones sin número (afirmación → fuente → fragmento)

1. **08-08-1990, Hurtado Miller anuncia en TV los precios nuevos y cierra con "Que Dios nos ayude"; sube la gasolina y lo básico.**
   https://www.npr.org/2022/01/20/1074394188/que-dios-nos-ayude · https://panamericana.pe/buenosdiasperu/politica/422121-dios-ayude-historia-fujishock-medida-marco-gobierno-alberto-fujimori
   → "Juan Carlos Hurtado Miller, presidente del Consejo de Ministros y ministro de Economía… apareció en televisión anunciando
   un gran incremento de los precios… Al terminar, dijo 'Que Dios nos ayude'"; "los precios de productos básicos como la gasolina
   aumentaron 30 veces su valor" (las 30 veces NO se dicen en voz).
2. **Hurtado Miller era jefe del gabinete y ministro de Economía; Fujimori llevaba once días.** Mismas fuentes → "solo once días
   después de asumir el poder, el gobierno de Alberto Fujimori implementó las primeras medidas" (asumió el 28-07-1990).
3. **Fujimori ganó la segunda vuelta de junio de 1990 prometiendo no hacer un shock.**
   Stokes, *Mandates and Democracy* (Cambridge UP, 2001), capítulo sobre el Perú de Fujimori,
   https://www.cambridge.org/core/books/mandates-and-democracy/explaining-policy-switches/DB9F420B9AE366A7FFAD306AA0FABE5F →
   "the theme of the new president's campaign had been opposition to a price adjustment or shock; the shock was his first major
   action upon taking office". Segunda vuelta 10-06-1990: https://rpp.pe/politica/elecciones/cual-fue-el-resultado-de-los-procesos-de-segunda-vuelta-desde-1990-noticia-967276
4. **Perú 1985–1990 (gobierno de Alan García): precios y tarifas controlados, varios tipos de cambio oficiales; lo cuenta la historia del BCRP.**
   https://www.bcrp.gob.pe/docs/Publicaciones/Memoria/Memoria-BCRP-1990.pdf → "cotización preferencial del Mercado Único de
   Cambios (MUC)… represión de la inflación mediante el atraso de precios y tarifas controlados";
   https://www.bcrp.gob.pe/docs/Publicaciones/libros/2022/historia-del-banco-central/historia-bcrp-v1-08.pdf → el gobierno de
   García (desde 1985) "llevó al Perú a su único episodio de hiperinflación";
   https://www.bcrp.gob.pe/docs/Publicaciones/Documentos-de-Trabajo/2018/documento-de-trabajo-007-2018-esp.pdf → "controles de
   precios y tipos de cambio múltiples produjo resultados contraproducentes".
5. **El programa de agosto de 1990 liberó precios, unificó el dólar y lo dejó flotar, y pasó a controlar el dinero.**
   https://www.bcrp.gob.pe/docs/Publicaciones/Revista-Moneda/moneda-192/moneda-192-02.pdf → "el programa de estabilización
   iniciado en agosto de 1990 eliminó los controles de precios y unificó el tipo de cambio, con flotación";
   https://www.bcrp.gob.pe/docs/Publicaciones/Documentos-de-Trabajo/2025/documento-de-trabajo-026-2025.pdf → "control de agregados monetarios".
6. **Nuevo sol en vigor desde julio de 1991, reemplaza al inti; desde 2015 se llama sol.**
   https://www.bcrp.gob.pe/docs/Transparencia/Normas-Legales/regulaciones/comunicado-18-IV-91.pdf (nuevo sol desde el 1-VII-1991,
   un millón de intis) · https://leyes.congreso.gob.pe/Documentos/2016_2021/ADLP/Ficha_Tecnica_Espanol/30381-FTE.pdf (Ley 30381
   cambia "Nuevo Sol" a "Sol").
7. **Pobreza 1985-86 → 1991 (cifra manual, organismo oficial).**
   https://www.bcrp.gob.pe/docs/Publicaciones/Documentos-de-Trabajo/1998/Documento-Trabajo-08-1998.pdf, cuadro 1 → "Pobreza 37,9
   55,3 48,2 45,3 44,1 / Pobreza extrema 14,9 24,2 …" (1985-86, 1991, 1994, 1995, 1996), fuente Instituto Cuánto (ENNIV); nota:
   "la ENNIV 1991 no incluyó la costa rural y la selva" (la voz lo dice). En el dataset manual, 1985-86 va como 1986 (la etiqueta lo aclara).
8. **Venezuela, 1-I-1976: por una ley de 1975 el petróleo pasa al Estado, con PDVSA al frente; la industria queda reservada al Estado.**
   Ley Orgánica que reserva al Estado la industria y el comercio de los hidrocarburos, G. O. Extraordinaria 1.769 del 29-08-1975,
   https://venezuela.justia.com/federales/leyes-organicas/ley-organica-que-reserva-al-estado-la-industria-y-el-comercio-de-los-hidrocarburos/gdoc/
   → art. 1 reserva al Estado la industria y el comercio de los hidrocarburos; los bienes de las concesiones pasan al Estado el
   01-01-1976 y PDVSA se crea como consecuencia de la ley (Brewer-Carías,
   https://allanbrewercarias.com/wp-content/uploads/2021/12/1077.-BREWER.-UN-POCO-DE-HISTORIA.-Creacipon-de-PDVSA-como-sociedad-de-unico-accionista.pdf).
9. **Caracazo: en febrero de 1989 el gobierno de Carlos Andrés Pérez sube gasolina y pasaje; el 27 estallan protestas; cientos de muertos.**
   Corte IDH, Caso del Caracazo vs. Venezuela, Serie C N.º 58 (11-11-1999) https://www.corteidh.or.cr/docs/casos/articulos/seriec_58_esp.pdf
   y N.º 95 (29-08-2002) https://www.corteidh.or.cr/docs/casos/articulos/seriec_95_esp.pdf; ficha https://www.corteidh.or.cr/tablas/fichas/caracazo.pdf
   → hechos del 27-02-1989 en Caracas, reconocidos por el Estado venezolano. Complemento:
   https://www.amnesty.org/ar/wp-content/uploads/sites/4/2021/06/amr530021990es.pdf → medidas de austeridad del gobierno de Pérez;
   "el 26 de febrero el gobierno anunció un nuevo y sustancial incremento a la tarifa del transporte público, que entró en vigor al
   día siguiente"; https://www.corteidh.or.cr/tablas/fichas/caracazo.pdf; cifra oficial 276 muertos (fiscal general), otras ~300
   (https://eldiario.com/2022/02/27/a-33-anos-de-el-caracazo/) → "cientos".
10. **5-II-2003: Convenio Cambiario N.º 1 (BCV y Ministerio de Finanzas) y Decreto 2.302 crean CADIVI; 6-II-2003 se publica el
    Decreto 2.304 (bienes y servicios de primera necesidad, base del control de precios).**
    https://venezuela.justia.com/federales/convenios-cambiarios/convenio-cambiario-n-1/gdoc/ · https://venezuela.justia.com/federales/decretos/decreto-n-2-302/gdoc
    → "Decreto Nº 2.302… 5 de febrero de 2003… Comisión de Administración de Divisas";
    https://venezuela.justia.com/federales/decretos/decreto-n-2-304/gdoc/ → "declaración de bienes y servicios de primera
    necesidad… Gaceta Oficial Nº 37.626 del 6 de febrero de 2003". El gobierno era el de Hugo Chávez (https://lapatilla.com/2013/10/08/el-cadivismo-segun-maduro-instrumento-creado-por-chavez-en-la-mira-de-su-hijo/).
11. **Ley Orgánica de Precios Justos, enero de 2014: tope a la ganancia, multas y penas.**
    Decreto 600, G. O. N.º 40.340 del 23-01-2014, texto en FAOLEX https://faolex.fao.org/docs/pdf/ven151805.pdf (objeto y sanciones);
    tope de 30 % y penas también en https://www.jetro.go.jp/biznews/2014/03/5329629f90498.html;
    https://www.laestrella.com.pa/economia/140125/ley-justo-precio-comercio-oficializan → "margen de ganancia máximo de 30 %" (no se dice
    el número); https://vlexvenezuela.com/vid/responsabilidad-penal-decreto-rango-709276325 (responsabilidad penal) y
    https://lapatilla.com/2014/02/01/estas-son-las-sanciones-que-aplicara-la-ley-organica-de-precios-justos/ (multas).
12. **El barril se abarata de golpe entre 2014 y 2015 (EIA).** https://www.eia.gov/todayinenergy/detail.php?id=24432 → "Brent
    spot averaged $52/b in 2015 … below the level in 2014" (no se dice número).
13. **Sanciones de EE. UU.: agosto de 2017 (EO 13808, deuda nueva) y enero de 2019 (PdVSA a la lista SDN).**
    https://ofac.treasury.gov/recent-actions/20190128 → designación de PdVSA el 28-01-2019 bajo la EO 13850;
    https://www.hklaw.com/publications/ofac-designates-petroleos-de-venezuela-sa-us-expands-sanctions-on-venezuelan-government-01-30-2019/
    → EO 13808 (24-08-2017) "restricted U.S. persons from… new Venezuelan government debt". La voz dice "sanciones financieras"
    para 2017 porque en marzo de 2015 (EO 13692) ya hubo sanciones a funcionarios individuales.
14. **BCV: en mayo de 2019, tras más de tres años sin cifras, publica la inflación de 2018 (la voz dice "una cifra propia de una
    hiperinflación"; no se le atribuye al BCV la palabra).** Página del BCV (INPC): https://www.bcv.org.ve/ (no encontré la nota de 2019 en el
    sitio); cobertura:
    https://www.vozdeamerica.com/a/banco-central-de-venezuela-reconoce-caída-de-economía-después-de-4-años-de-silencio/4936973.html ·
    https://www.elheraldo.co/mundo/2019/05/29/venezuela-cerro-2018-con-inflacion-de-130-060-segun-el-banco-central-636712/ →
    "después de un silencio estadístico de más de tres años… inflación llegó a 130.060 % en 2018" (sin número en voz).
15. **R4V: Perú es el 2.º país de acogida de venezolanos; Colombia el 1.º.**
    https://www.r4v.info/sites/default/files/2024-06/Stock%20Map_Portrait_VF_Spa2.pdf (Colombia 2,86 M; Perú 1,54 M) ·
    https://www.bloomberglinea.com/latinoamerica/de-mexico-a-argentina-los-paises-que-mas-migrantes-venezolanos-acogen-en-2025/
    → "Perú (1.662.889) es el segundo país de recepción… Colombia continúa siendo el país que más acoge" (sin número en voz).
16. **Empleo vulnerable: "lo estima la OIT, con datos del Banco Mundial".** `SL.EMP.VULN.ZS` es estimación modelada OIT publicada en WDI.

17. **Paro petrolero de diciembre de 2002 a comienzos de febrero de 2003, justo antes del control de cambios.**
    CEPAL, Estudio económico (Venezuela) https://repositorio.cepal.org/server/api/core/bitstreams/5e29b456-1b5b-43a8-934f-6d0ff363b155/content
    → "la paralización… se prolongó desde diciembre del 2002 hasta principios de febrero del 2003"; el control se impuso para
    frenar la fuga de capitales tras la huelga (https://www.infobae.com/2013/02/06/1066070-venezuela-10-anos-ferreo-control-cambio/).
18. **Guerra del Golfo y renta petrolera de 1990**: la cifra (9,5 % en 1988 → 28,1 % en 1990) es WDI `NY.GDP.PETR.RT.ZS`; la guerra
    del Golfo (agosto de 1990) es contexto histórico general.

## Ronda 2 (17-12-2026): cambios del revisor aplicados
- Los 10 obligatorios y los 2 recomendados del veredicto `salida/revisiones/guiones/tesis-venezuela-peru-precios.json`: base 2001
  junto a la de 2003 (VEN +26,0 %, PER +46,6 %), paro petrolero, minería peruana 2003–2007 (1,74 → 12,61 %, escena y gráfico
  propios porque un gráfico lleva un solo indicador), década perdida 1981–1990 (−30,7 %), matiz de la pobreza (hiperinflación y
  ajuste no se separan; título del gráfico "Perú: pobreza, 1985-86 y 1991"), significado nuevo, sanciones 2016–2019 (−47,4 %) con
  anotación de la pandemia, BCV sin la palabra "hiperinflación", fuentes firmes, renta petrolera de 1990 tras el +7 % de 1991,
  matiz en esperanza de vida (Perú pasa a Venezuela en 2008, antes de la caída del barril). `siguiente` apunta al largo del
  jue 24-12-2026 "Perú dejó de pagar su deuda y Colombia no. ¿Quién ganó?", sin cifras. La escena del 08-08-1990 se queda acá.
- Tráiler: cambios 1, 2, 3 y 4 del veredicto; título del gráfico de pobreza igual al del largo; 120 palabras habladas.

## Cifras
Todas recalculadas por `scripts/verificar-cifras.mts` (ronda 2: 44 en escenas + 3 del número que nadie mira en el largo, 4 en el tráiler; 0 fuera de tolerancia); salida en
`venezuela-peru-precios.validadores.txt`.

## Quitado por no verificable
- Las "30 veces" de la gasolina (sin dataset), el 30 % de tope de la Ley de Precios Justos, el 130.060 % del BCV, el número de
  migrantes en Perú, el precio del Brent en dólares y la idea de que la lista de productos con precio máximo "se alargaba".

## Largo, recomendados de la ronda 2 (17-12-2026)
19. **Venezuela volvió a controlar el dólar y los precios en 1994 y los soltó dos años después (abril de 1996, Agenda Venezuela).**
    Decreto 2.304 (G. O. 37.626, 06-02-2003), art. 6 → deroga el "Decreto N° 243 del 27 de junio de 1994, publicado en la Gaceta
    Oficial N° 35.491 del 28 de junio de 1994" (decreto de precios de 1994): https://venezuela.justia.com/federales/decretos/decreto-n-2-304/gdoc/ ·
    USTR, National Trade Estimate 1997 (Venezuela) https://ustr.gov/archive/assets/Document_Library/Reports_Publications/1997/1997_National_Trade_Estimate/asset_upload_file5_2694.pdf
    → "abandoned the exchange and price controls it had established in 1994… in April 1996 introduced a series of reforms" ·
    Agenda Venezuela 1996: https://rafaelcaldera.com/wp-content/uploads/1996/08/La-Agenda-Venezuela-1996.pdf · control de cambio
    "integral… a partir de julio de 1994" (https://core.ac.uk/download/76483882.pdf). La voz: "en 1994 volvió a controlar el dólar y
    los precios, y los soltó dos años después".
20. **Empleo vulnerable**: la voz dice ahora "Según estimaciones de la Organización Internacional del Trabajo que publica el Banco
    Mundial" (SL.EMP.VULN.ZS es estimación modelada OIT publicada en WDI).

## Tráiler v2 (pieza nueva, dom 27-12-2026 13:00)
Archivo: `contenido/guiones/2026-12-17-grafico-venezuela-peru-trailer-v2.json`, id `pendiente-grafico-venezuela-peru-trailer-v2`,
`enlaceLargo` = `pendiente-tesis-venezuela-peru-precios`. Título: "Perú pasó a Venezuela en 2017. ¿Fueron los precios?" (51 c).
119 palabras habladas (contarPalabrasHabladas). Fallas del tráiler viejo (veredicto r2) evitadas:
- B2: el título no usa "el doble"; su cifra es el cruce de 2017 (razón PER/VEN 2017 = 1,09, declarada en la escena 1). En voz,
  "más del doble" = 2,42 (PER/VEN 2022) y "al revés" = 2,39 (VEN/PER 1980), ambas declaradas.
- B5: la caída venezolana se corta en 2019 (2013 → 2019: −61,8 %, "más de tres quintos"); el gráfico principal anota "2020: pandemia".
  Las sanciones van con "luego" (EO 13808, agosto de 2017; punto 13).
- "también" tiene antecedente: la escena 2 dice que Venezuela fijó dólar y precios; la 3, "Pero Perú también fijó precios, hasta la
  hiperinflación" (puntos 4 y 5), y la pobreza de 1991 va después de nombrar la hiperinflación (punto 7; gráfico "Perú: pobreza, 1985-86 y 1991").
- Unidad dicha en voz: "corregido por costo de vida" (Maddison, PPA de 2011).
- Hechos sin número: control del dólar y precios en 2003 (punto 10), liberación de agosto de 1990 (puntos 1 y 5). Texto nuevo
  respecto del largo y del tráiler viejo (otra apertura, otro orden, otro título).

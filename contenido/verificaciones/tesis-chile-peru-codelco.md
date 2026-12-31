# Verificación: Chile guardó Codelco y Perú vendió sus minas (largo + anticipo)

Guiones:
- `contenido/guiones/2026-12-31-tesis-chile-peru-codelco.json` (largo, jue 07-01-2027 19:00 Chile)
- `contenido/guiones/2026-12-31-grafico-chile-peru-codelco-trailer.json` (Short anticipo, mié 06-01-2027 13:00 Chile)

Títulos: largo "Chile guardó Codelco y Perú vendió sus minas. ¿Quién ganó?" (el fijado; es verdadero: Chile no
privatizó Codelco y Perú vendió sus mineras estatales en los noventa); Short "Chile nunca vendió Codelco. Hoy saca 1 de cada 4 toneladas"
(ronda 2; antes "Chile no vendió Codelco, pero su cobre nuevo es privado"); miniatura "VENDER O GUARDAR".

Escrito el 31-12-2026; ronda 2 del largo el mismo día (cambios al final). Las cifras de WDI se recalculan con `scripts/verificar-cifras.mts` contra la caché del repo.
En esta sesión la red solo dejó usar el buscador web: WebFetch no llegó a usgs.gov, pubs.usgs.gov, cochilco.cl, gob.pe,
cepal.org ni commons.wikimedia.org. La única fuente primaria leída entera fue el capítulo de Perú del USGS Minerals
Yearbook 1994 (descargado y pasado por `pdftotext`); el resto se confirmó con lo que muestran los resultados de búsqueda
de cada página oficial, cruzado con una segunda fuente cuando la hubo.

## Hechos sin número

| # | Afirmación (dónde) | Fuente primaria | Estado |
|---|---|---|---|
| 1 | 11-07-1971: el Congreso aprueba por unanimidad la reforma constitucional que nacionaliza la gran minería del cobre (gancho, c0e1) | Ley 17.450, BCN https://www.bcn.cl/leychile/navegar?idNorma=29026 · Archivo Nacional (aprobada en Congreso Pleno por unanimidad el 11-07, promulgada el 15-07, publicada el 16-07-1971) https://www.archivonacional.gob.cl/sites/www.archivonacional.gob.cl/files/images/articles-8083_archivo_01.pdf · Memoria Chilena https://www.memoriachilena.gob.cl/602/w3-article-96318.html | ✓ (la voz usa la fecha de la votación) |
| 2 | La reforma deja escrito que el Estado es dueño de todas las minas (c0e1) | Ley 17.450 agrega al art. 10 N.º 10 de la Constitución de 1925 el "dominio absoluto, exclusivo, inalienable e imprescriptible de todas las minas"; la Constitución de 1980 lo repite en el art. 19 N.º 24 (Revista Chilena de Derecho, UC; BCN idNorma=29026) | ✓ |
| 3 | Antes de 1971, Chuquicamata era de Anaconda y El Teniente de Kennecott, empresas de EE. UU. (c0e0) | Memoria Chilena, "La nacionalización de la gran minería del cobre (1964-1971)" https://www.memoriachilena.gob.cl/602/w3-article-3622.html · Codelco, historia https://codelco.com/memoria2023/site/docs/20240522/20240522193919/2__nuestra_historia.pdf | ✓ |
| 4 | En 1976 el gobierno militar junta esas minas en una sola empresa: Codelco (c0e1) | Decreto Ley 1.350 (dictado el 30-01-1976, publicado el 28-02-1976), BCN https://www.bcn.cl/leychile/navegar?idNorma=6578 · Codelco sitúa su creación el 01-04-1976 | ✓ (la voz dice solo "en 1976") |
| 5 | En la segunda mitad de los ochenta el mismo régimen privatiza Endesa, CAP y LAN; Codelco no (c0e2) | Hachette, CEP, privatizaciones 1985-1989 https://static.cepchile.cl/uploads/cepchile/2022/09/04_hachette.pdf · Radio U. de Chile (Mönckeberg: Endesa, CAP, Iansa, Entel, LAN Chile, Soquimich entre 1985 y 1990) https://radio.uchile.cl/?p=373337 · Codelco sigue siendo empresa del Estado (DL 1.350 vigente, Ley 20.392 de 2009) | ✓ |
| 6 | En 1982 una ley fija las reglas para pedir concesiones mineras (c0e2) | Ley 18.097, Orgánica Constitucional sobre Concesiones Mineras, publicada el 21-01-1982; art. 2: cualquier persona puede adquirir concesiones. BCN https://www.bcn.cl/leychile/navegar?idNorma=29522 | ✓ |
| 7 | Escondida: mina privada en el desierto de Antofagasta, construida con capital extranjero, arranca a fines de 1990 (c0e5, c2e5) | Northern Miner, "Escondida built on risk-sharing": empezó a producir concentrado en diciembre de 1990, tras 2,5 años de obra (BHP, RTZ y un consorcio japonés) https://www.northernminer.com/news/escondida-built-on-risk-sharing/1000137054/ · BHP fecha el inicio oficial de operaciones el 14-03-1991 https://www.bhp.com/es/news/articles/2026/03/escondida-celebrates-35-years-leading-global-copper-production-in-chile | ✓ con matiz: la voz dice "arrancó a fines de 1990" (primer concentrado); BHP celebra 1991 |
| 8 | 01-01-1974: el gobierno de Juan Velasco toma la Cerro de Pasco Corporation y la convierte en Centromin (c1e0) | USGS Minerals Yearbook 1973, Perú ("officially to take possession of Cerro de Pasco Corp. on January 1, 1974, renaming the operation Centromin-Perú") · Cambridge, International Legal Materials, decreto ley de nacionalización https://cambridge.org/core/journals/international-legal-materials/article/abs/peru-decreelaw-setting-forth-the-nationalization-of-cerro-de-pasco-corporation/9FB966AFD1E909B3E3A8EEDD04A6E682 | ✓ |
| 9 | 1975: expropiación de Marcona, nace Hierro Perú (c1e0) | USGS Minerals Yearbook 1975, Perú: "In July, the assets of Marcona Mining Co. were nationalized by Decree Law 21228"; sucesora: Empresa Minera del Hierro del Perú (Hierro Perú). Velasco cae en agosto de 1975 | ✓ |
| 10 | 1991: un decreto crea la COPRI, la comisión que vende las empresas del Estado (gancho "veinte años después", c1e1) | Decreto Legislativo 674 (publicado el 27-09-1991), MEF https://www.mef.gob.pe/contenidos/inv_privada/normas/inv_priv/D_Leg_674.pdf · USGS MY 1994, Perú (leído entero): "The privatization process was managed by the Comisión de Promoción de la Inversión Privada (COPRI)"; el programa empezó el 19-07-1991 | ✓ |
| 11 | 1992: Marcona (Hierro Perú) pasa a Shougang, siderúrgica china (c1e1, anotación c1e5) | USGS MY 1992, Perú: entre las 10 empresas privatizadas en 1992, "the only iron ore Marcona Mine operated by Hierro del Peru"; USGS MY 1994: "HIERROPERU owned by China's Shougang Corporation" · acuerdo firmado el 01-12-1992 | ✓ |
| 12 | Tintaya pasa a la estadounidense Magma Copper (c1e2) | USGS MY 1994, Perú (leído): "During 1993-94, three state-owned companies were privatized: Empresa Minera Especial Tintaya S.A. (TINTAYA), which was acquired by a consortium of Magma Copper Co. and Global Magma Ltd., of the United States for $273 million" | ✓ |
| 13 | Cerro Verde pasa a Cyprus (c1e2) | USGS MY 1994, Perú (leído): "Cyprus Minerals Company, a U.S. firm based in Denver, Colorado, the new owner of the Cerro Verde copper open pit" · El Búho (licitación COPRI/CEPRI, noviembre de 1993; toma de posesión en 1994) https://elbuho.pe/archivo/2019/04/12/cerro-verde-y-el-compromiso-tributario-olvidado/index.html | ✓ (la voz no da año) |
| 14 | Antamina, en 1996, a dos mineras canadienses (c1e2) | Contrato de transferencia de Centromin a Rio Algom e Inmet (50 % y 50 %), etapa desde el 06-09-1996 https://international.vlex.com/vid/the-development-of-large-971590682 · Northern Miner, "Rio, Inmet bid for Peruvian play" https://www.northernminer.com/news/rio-inmet-bid-for-peruvian-play/1000096833/ · MIGA https://miga.org/project/compania-minera-antamina | ✓ (julio o septiembre según la fuente; la voz dice solo 1996) |
| 15 | 1997: la fundición de La Oroya pasa a Doe Run (c1e2) | Corte Permanente de Arbitraje, caso Renco/Doe Run (contrato de transferencia de acciones de Metaloroya del 23-10-1997) https://pcacases.com/web/sendAttach/25549 | ✓ |
| 16 | Petroperú sigue siendo del Estado (c1e2) | Petróleos del Perú S.A., empresa estatal de derecho privado (MINEM/FONAFE); USGS MY 1994 la cita entre las empresas aún estatales | ✓ |
| 17 | La Oroya paró en 2009, sin crédito y con su plan ambiental (PAMA) pendiente (c3e3) | Nota de prensa del Congreso del Perú (planta paralizada desde junio de 2009) https://www.congreso.gob.pe/Docs/congresistas2011/JesusHurtado/files/notas_prensa/notas_17.pdf · Actualidad Ambiental (circuitos parados entre fines de mayo y el 02-06-2009; acreedores exigían resolver el PAMA) https://www.actualidadambiental.pe/doe-run-paraliza-toda-su-produccion/ · Ley 29410 (oct. 2009, nueva prórroga del PAMA) | ✓ |
| 18 | En 2023 Codelco sacó su menor cantidad de cobre propio desde 1998 (c3e3) | Codelco, resultados 2023: 1.324.554 t de cobre propio https://codelco.com/prensa/2024/codelco-cerro-2023-con-un-ebitda-de-us-4-184-millones-y-una-produccion · Plusmining y Bloomberg (vía DF): la más baja desde 1998, 25 años https://www.df.cl/empresas/mineria/codelco-insiste-en-que-puede-revertir-la-caida-de-la-produccion · Mining.com/Reuters https://www.mining.com/web/codelcos-2023-production-declines-but-recovery-seen-this-year/ | ✓ |
| 18b | Codelco le deja al fisco chileno buena parte de lo que gana (c3e3) | Codelco, "Codelco aportó al Fisco US$ 1.534 millones en 2024" https://codelco.com/codelco-aporto-al-fisco-us-1-534-millones-en-2024 · resultados 2021: aporte directo de US$ 5.572 millones, el mayor en una década https://codelco.com/prensa/2022/codelco-cierra-2021-con-us-7-394-millones-de-dolares-en-excedentes-para | ✓ (sin cifra en la voz: codelco.com no está en la lista OFICIAL de `verificar-cifras` para datos manuales) |
| 19 | Escondida "ya saca casi tanto como toda Codelco" (c2e5) | USGS, perfil de Chile 2024 (citando a Cochilco): Codelco 26 % del cobre de mina; Minera Escondida 23 % https://www.usgs.gov/centers/national-minerals-information-center/chile | ✓ |
| 20 | El cobre nuevo de Chile casi no salió de Codelco (gancho, c2e5, c3e5) | Chile pasó de unos 1,59 a 5,5 millones de t (filas C1 y C3); Codelco, de 1,195 (1990) a 1,33 propias o 1,44 con coligadas (2024, Memoria Codelco 2024 https://codelco.com/memoria2024/perfil-corporativo): Codelco explica entre el 3 % y el 6 % del aumento | ✓ |
| 21 | El precio del cobre sube desde comienzos de los 2000 por la demanda china y baja desde 2012 (c2e0, c2e6) | BCRP, Memoria 2015 (precio del cobre a la baja desde 2011) https://www.bcrp.gob.pe/docs/Publicaciones/Memoria/2015/memoria-bcrp-2015-1.pdf · USGS Mineral Commodity Summaries, cobre (series de precio). Lo respaldan las rentas mineras del WDI en pantalla | ✓ |
| 22 | Ecuador apostó al agua y Perú al gas (pedido de suscripción c1e5, siguiente) | OWID (caché del repo): electricidad hidroeléctrica de Ecuador 78 % en 2020; gas en Perú entre 35 % y 46 % desde 2010 (`share-electricity-hydro`, `share-electricity-gas`). Apagones de hasta 14 h en Ecuador desde el 25-10-2024: El Universo https://www.eluniverso.com/noticias/economia/gobierno-anuncia-cortes-de-luz-de-hasta-14-horas-diarias-nota/ · Primicias https://primicias.ec/economia/horarios-cortes-luz-cambios-ecuador-reprogramacion-crisis-electrica-81937 | ✓ (el título del próximo largo es el de `contenido/guiones/2026-12-31-tesis-ecuador-peru-luz.json`) |
| 23 | "Un minero de Calama", "dos vecinos en Arequipa y Antofagasta" | Son ejemplos y se dicen como tales ("Piensa en…"); no afirman un caso real | ✓ |

## Cifras manuales (fuente oficial; las recalcula `verificar-cifras` contra los valores declarados)

| # | Dato declarado | Fuente | Estado |
|---|---|---|---|
| C1 | Perú, cobre de mina 1990: 318.000 t | USGS Minerals Yearbook 1994, The Mineral Industry of Peru, tabla 1 (leída): "Copper: Mine output, Cu content 318,000 (1990) 382,000 369,000 375,000 384,000 (1994)" https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/country/1994/9519094.pdf | ✓ (1990 fue un año de crisis; la voz lo dice: "en plena crisis") |
| C2 | Perú, cobre de mina 2024: 2.736.150 t | MINEM, Boletín Estadístico Minero dic. 2024 (2.736.150 TMF, −0,7 % frente a 2.755.244 en 2023) https://www.gob.pe/institucion/minem/colecciones/12125-estadisticas-mineras · coincide con USGS MCS 2026 (2.740 kt) | ✓ (confirmado por resultados de búsqueda; gob.pe no abrió) |
| C3 | Chile, cobre de mina 2024: 5.500.000 t | USGS, perfil de Chile 2024: "total production of copper concentrates and solvent extraction was 5.5 million metric tons" · Cochilco: 5,5 Mt, +4,9 % | ✓ |
| C4 | Chile, cobre de mina 1990: 1.588.000 t | Documento del gobierno de Chile (Codelco 1.195.000 + ENAMI 142.000 + privados 252.000 = 1.589.000 t) y USGS MY 1990, Chile, tabla de estructura (Codelco 1,195 kt); otras fuentes: "1,6 millones" | ✓ con matiz: solo se usa en "unas cinco veces" (1.588/318 = 4,99; con 1,6 Mt, 5,03) |
| C5 | Codelco, % del cobre de mina de Chile: 75,3 % (1990) y 26 % (2024) | 1990: 1.195/1.588 (C4). 2024: USGS perfil de Chile 2024 ("CODELCO accounted for 26% of Chile's total mined copper production") | ✓ (la voz: "tres de cada cuatro" y "una de cada cuatro", desvío 0,4 % y 3,8 %) |
| C6 | Perú privatizó 29 empresas en 1994 | USGS MY 1994, Perú (leído): "During 1994, the Government privatized 29 firms collecting $2.6 billion" | ✓ (la `fuenteUrl` del dato apunta a la página de Perú del USGS; el PDF exacto está en las fuentes del guion) |

## Cifras de WDI (las recalcula `verificar-cifras`)

Banco Mundial, WDI (CC BY 4.0), caché del repo. Largo: 45 cifras declaradas; Short: 4. Resultado de los dos:
"TODAS LAS CIFRAS CUADRAN". Indicadores: NY.GDP.PCAP.KD (US$ de 2015), NY.GDP.PCAP.PP.KD (PPA 2021, solo 2025),
NY.GDP.MINR.RT.ZS (último año 2021), TX.VAL.MMTL.ZS.UN (Perú sin 2025: por eso el número final usa 2024),
BX.KLT.DINV.WD.GD.ZS, SI.POV.UMIC (línea de US$ 8,30 al día).
Frases sin número comprobadas en la serie: "por primera vez en este recorrido, la distancia se achica" (razón CHL/PER de
NY.GDP.PCAP.KD: 1,95 en 1990, sube hasta 2,65 en 2004 y baja a 2,19 en 2013; entre 1971 y 1990 solo crece desde 1975);
"todavía por encima de antes" (pobreza Perú 2024 36,2 % contra 33,6 % en 2019); "la distancia de 1990 no se acortó"
(1,95 en 1990 contra 2,16 en 2025, US$ de 2015).

## Fotos (todas con `archivo` confirmado por búsqueda; el largo pasa el ritmo aunque fallen todas)

- `File:Chuquicamata 1925.jpg` (c0e3) · `File:Mina de Chuquicamata, Calama, Chile, 2016-02-01, DD 121.JPG` (gancho, c2e4;
  Diego Delso, foto del día de Commons el 12-12-2016) · `File:Escondida Copper Mine, Atacama Desert, Chile 2009-12-09 lrg.jpg`
  (c2e5; NASA, astronauta, 1.440 × 960) · `File:Puerto de Callao.jpg` (c1e3) y `File:Miraflores foggy Skyline (Lima Peru).jpg`
  (promesa, c2e2): las dos ya usadas en el largo aprobado Argentina–Perú.
- Todas van `dividido` con un gráfico (o en gancho/promesa): si Commons falla, la escena queda con su gráfico. Prueba hecha en
  esta sesión sin acceso a Commons: las 7 fotos fallaron y `preparar-tesis` dio "ritmo: sin errores" a 0,32, 0,335 y 0,35.

## Ronda 2 del largo (31-12-2026, tras el veredicto `salida/revisiones/guiones/tesis-chile-peru-codelco.json`)

| # | Cambio | Fuente o comprobación |
|---|---|---|
| R1 | Número final: TX.VAL.MMTL.ZS.UN no cuenta el oro (SITC 27, 28 y 68; el oro no monetario es SITC 971). La voz lo dice ("esa cuenta del Banco Mundial deja fuera el oro, y Perú exporta mucho oro") y cierra con "Guardar o vender, los dos siguen viviendo de lo que sale de la tierra". Título del gráfico "2024: metales en lo que se vende (sin el oro)"; etiqueta del dataset "Minerales y metales, sin oro". Se retiró "el que guardó su minera estatal depende más", que era falso | Definición WDI de TX.VAL.MMTL.ZS.UN (secciones SITC 27, 28 y 68); SNMPE/Andina: la minería fue el 63 % de las exportaciones peruanas de 2024 y el oro, cerca de un tercio de eso. En la caché, Perú 2024: alimentos 21,2 + manufacturas 7,4 + minerales y metales 47,8 = 76,4 %; el resto es sobre todo oro y combustibles |
| R2 | Reenganche final y descripción sin "el dato que da vuelta el título" | Texto |
| R3 | c2e2: "La distancia entre los dos, que venía abriéndose desde 1975, por fin se achica." (antes "por primera vez en este recorrido") | Razón CHL/PER de NY.GDP.PCAP.KD: 0,87 (1975), 1,95 (1990), 2,65 (2004), 2,19 (2013) |
| R4 | c1e0: Perú estatizó "buena parte de su minería, aunque no toda": Toquepala y Cuajone siguieron con la estadounidense Southern. c1e4: "Una parte sale de minas que nunca fueron del Estado, como las de Southern." Significado: "también en minas que nunca fueron del Estado" | USGS MY 1994, Perú (leído): "Southern Peru Copper Corp. (SPCC), also a large mining company, is privately owned"; "SPCC remained the largest copper producer in the country with an output of 242,976 mt ... at Toquepala and Quajone" (63 % de 383.756 t en 1994). Fuente agregada a `props.fuentes` |
| R5 | Remate sin causa implícita: "Perú ganó en toneladas. Chile ganó en ingreso por persona." | ×8,6 en cobre de Perú contra ×3,5 de Chile (C1 a C4); +182 % contra +155 % por persona desde 1990 |
| R6 | Gancho de 53 palabras (sin "Hoy los dos sacan mucho más cobre") | Texto |
| R7 | Pedido de suscripción (versión ronda 3, la vigente): «Vender no alcanzó para acercarse a Chile. El domingo, otra pareja de decisiones opuestas: Ecuador apostó al agua para su luz y Perú sumó gas. Si quieres ver a quién le alcanzó, suscríbete.» Lo de ronda 2 («uno apostó al agua y el otro sumó gas… quién quedó sin luz») y la versión intermedia del coordinador («Esa clase de sorpresa…») ya no están | OWID (fila 22); el largo Ecuador–Perú va el domingo 10-01-2027 19:00 según el coordinador |
| R8 | Foto de c2e4 (voz: "un lugar que no es de Codelco") = Escondida; Chuquicamata pasa a c2e5, donde la voz habla de Codelco, con pie "Chuquicamata, mina de Codelco, Calama (2016)" | Commons (sección Fotos) |
| R9 | Generalizaciones matizadas: "casi todo el cobre nuevo de Chile lo sacaron otros, no Codelco" (Codelco explica entre 3 % y 6 % del aumento, fila 20); "lo sacaron sobre todo privados"; "creció sobre todo con minas privadas"; "China pide cada vez más metales" (antes "como nunca"); "Después vienen otras" (antes "las demás"); "pasó a depender menos del metal" (antes "cada vez menos": la serie baja con altibajos); "el precio del cobre también pesó" (sin "y mucho", que no se mide); reenganche c2e6 sin prometer separar "qué parte era del metal" | Series de la caché y filas citadas |
| R10 | `siguiente` con el título final del largo del domingo: "Ecuador apostó al agua. Perú sumó gas. ¿Quién quedó sin luz?" | Encargo del coordinador |

Pendiente que no se puede hacer en esta sesión: repetir `preparar-tesis` con voz real y con acceso a Commons antes de renderizar
(lo pide el revisor como OBLIGATORIO previo al render; aquí solo hay voz simulada y Commons bloqueado).

## Ronda 3 del largo (31-12-2026, tras `salida/revisiones/guiones/tesis-chile-peru-codelco-r2.json`)

| # | Cambio | Comprobación |
|---|---|---|
| T1 | Pedido de suscripción con el texto del revisor, precedido de «Vender no alcanzó para acercarse a Chile», que lo ata al dato recién dicho (Perú +26 % contra Chile +67 % entre 1990 y 2002) | Fila R7 |
| T2 | Una sola medida, la del gráfico (PIB por persona en US$ de 2015, «lo que produce cada persona»): remate «Perú multiplicó más su cobre. Chile multiplicó más lo que produce cada persona.»; c3e5 «Perú multiplicó más su cobre. Chile hizo crecer más lo que produce cada persona.», rótulo «MÁS COBRE NUEVO: PERÚ» y anotación «Chile: +182 % por persona». Se quitó «ingreso» de la voz (c1e5, c3e5, c3e6) y de la descripción; solo queda «países de ingreso medio alto», que es el nombre de la línea de pobreza. El rótulo propuesto por el revisor no cabe (tope de 28 caracteres) | Cobre: Perú ×8,6, Chile ×3,5 (C1 a C4). NY.GDP.PCAP.KD 1990–2025: Chile ×2,82 (+181,7 %), Perú ×2,55 (+154,6 %). El revisor comprobó que con INB o consumo por persona el resultado es el mismo |
| T3 | Gráficos manuales de dos puntos: c1e4 pasa a `contador` (Perú 2024, toneladas), c2e4 a `ranking` (CHL y PER, cortes 1990 y 2024), c2e5 a `contador` (Codelco 2024, 26 %). Ninguno dibuja ya una trayectoria que no se conoce | — |
| T4 | Oraciones de más de 18 palabras partidas (c0e4, c1e3, c2e3, c3e2 y además gancho/promesa, c0e1, c0e2, c0e5, c1e0, c1e1, c3e3, c3e4, c3e5, c3e7, número final) | Texto |
| T5 | c0e1: «esas minas pasan a una sola empresa: la Corporación Nacional del Cobre, Codelco» | DL 1.350 (fila 4) |
| T6 | Anotación «El cobre empieza a abaratarse» en 2012, alineada con c2e6 | Fila 21 |

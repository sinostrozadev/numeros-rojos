# Verificación: Brasil y Perú, gasto en salud y años de vida (largo + tráiler)

Guiones: `contenido/guiones/2026-12-24-tesis-brasil-peru-salud.json` (dom 03-01-2027 19:00) y
`contenido/guiones/2026-12-24-grafico-brasil-peru-salud-trailer.json` (vie 01-01-2027 13:00, anticipo).
Verificado el 24-12-2026. Esta sesión no llega a api.worldbank.org, ourworldindata.org, commons.wikimedia.org,
planalto.gov.br ni camara.leg.br: las cifras salen solo de la caché de `contenido/datos/wdi/` y los hechos sin número se
confirmaron con WebSearch (fragmentos de los resultados) o vienen del encargo como ya verificados (marcados así).

## Decisiones sobre los datos
- **Gasto en salud = `SH.XPD.CHEX.PC.CD`, dólares corrientes al tipo de cambio de cada año, sin corregir por precios.** La voz
  lo dice dos veces (cap. 1: "ese gasto está en dólares, y los dólares se mueven con la moneda"; número final: "en dólares de cada
  año, con la inflación adentro") y la descripción lo repite. 2023: Brasil 1.009,8 / Perú 445,5 = 2,27, por eso la voz dice
  "más del doble" (el título del encargo dice "el doble": 2,27 lo cumple con holgura, no lo exagera).
- **No se dice que los precios de la salud sean más altos en Brasil**: no hay en caché un dato de precios del sector salud, y la
  comparación PPA vs dólares de mercado del PIB por persona no muestra una diferencia grande de nivel de precios entre los dos.
  En su lugar, el giro del cap. 1 muestra cómo el tipo de cambio mueve la cifra (gasto de Brasil 2014→2015: −22,8 %; dólar oficial
  `PA.NUS.FCRF` 2,35 → 3,33 reales).
- **Riqueza contra gasto, misma unidad y mismo año (ronda 1 del revisor)**: la voz compara el PIB por persona en US$ corrientes
  (`NY.GDP.PCAP.CD`, 2023: Brasil 10.377,6 / Perú 7.919,0 = 1,31, "poco menos de un tercio mayor") con el gasto en salud en US$
  corrientes de 2023 (2,27). Ya no se cruza PPA 2025 con dólares de mercado 2023.
- **Electricidad (`EG.ELC.ACCS.ZS`) se descartó**: está en caché pero fuera de `catalogo.json` (aviso de `verificar-cifras`).
- **`SH.XPD.CHEX.GD.ZS` y `SH.XPD.OOPC.CH.ZS` están en el catálogo pero no en caché**: no se usan (gasto como % del PIB y gasto de
  bolsillo quedan fuera; sin red no se pueden bajar).
- **Muertes por COVID: sin número en la voz.** 180.764 (revisión del 31-05-2021) no está en un dataset con licencia en caché; la
  voz dice solo que tras la revisión Perú pasó a la tasa por habitante más alta del mundo.
- **Causas de la esperanza de vida**: agua, vacunas, dieta, desigualdad y violencia se nombran como factores posibles, sin cifra y
  diciendo "No tengo datos de todo eso para los dos países". Solo se mide la desigualdad (Gini) y la pobreza; la voz dice
  "Los datos no lo separan".
- **Cruces de la esperanza de vida, comprobados año por año en la caché** (dif. Perú − Brasil): 1998 −0,12; 1999 +0,09 (pasa
  Perú); 2007 +0,02; 2008 −0,37 (vuelve Brasil); 2013 −0,02; 2014 +0,44 (otra vez Perú); 2019 +0,47; 2020 −0,67; 2021 −1,44
  (Brasil adelante); 2022 +1,96; 2023 +1,89; 2024 +1,92. "Perú volvió adelante" desde 2022 se cumple en todos los años con dato.
  Por eso la voz dice que Brasil quedó adelante "en 2020 y en 2021" (dos años, no uno) y el significado ancla la ventaja peruana
  "desde 2014, salvo en la pandemia", y dice que en los noventa y entre 2008 y 2013 iba adelante Brasil (1990 a 1998 y 2008 a
  2013 en la caché; "los noventa" cubre 1990 a 1998, en 1999 pasa Perú por 0,09 años).
- **Mortalidad infantil (`SP.DYN.IMRT.IN`)**: Perú queda debajo de Brasil desde 2016 sin volver a cruzar (2015: 13,8 vs 13,7).
  La voz dice "la estimación es de 11 en Perú y unos 12 en Brasil" (son estimaciones del grupo interagencial de la ONU que publica
  el Banco Mundial, no registros).

## Afirmaciones sin número recalculable (afirmación → fuente → fragmento)

1. **Brasilia, 05-10-1988: en el Congreso, Ulysses Guimarães levanta en alto la nueva Constitución.**
   https://www2.camara.leg.br/atividade-legislativa/plenario/discursos/escrevendohistoria/centenario-deputado-ulysses-guimaraes/discurso-de-05101988
   · https://noticias.stf.jus.br/?p=18125 · https://www.nationalgeographicbrasil.com/historia/2024/10/dia-da-promulgacao-da-constituicao-de-1988-saiba-como-foi-criada-a-constituicao-cidada-brasileira
   → Ulysses presidió la sesión solemne de promulgación del 5 de octubre de 1988 en el plenario de la Cámara de Diputados; "ergueu
   para o alto uma edição da nova Constituição"; promulgada a las 15:50 (Agência Senado, vía STF).
2. **Art. 196: "A saúde é direito de todos e dever do Estado"** (la voz lo traduce: «La salud es derecho de todos y deber del Estado»).
   Constitución de 1988, https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm (verificado en el encargo; el mismo
   artículo sigue: "garantido mediante políticas sociais e econômicas… e ao acesso universal e igualitário às ações e serviços").
   "Treinta y cinco años después" = 2023, el año del dato de gasto.
3. **1990: la Ley 8.080 pone en marcha el SUS; público y universal; no pide seguro; en los servicios públicos no se cobra.**
   Ley 8.080 del 19-09-1990 (verificado en el encargo, camara.leg.br), https://www.planalto.gov.br/ccivil_03/leis/l8080.htm;
   art. 2 → "A saúde é um direito fundamental do ser humano, devendo o Estado prover as condições indispensáveis ao seu pleno
   exercício" (https://www.cofen.gov.br/wp-content/uploads/2015/12/Lei-8080-SUS.pdf); art. 43 → "A gratuidade das ações e serviços
   de saúde fica preservada nos serviços públicos contratados, ressalvando-se as cláusulas dos contratos ou convênios
   estabelecidos com as entidades privadas" (https://vademecumprevidenciario.com.br/legislacao/nivel/lei_00080801990/das-disposicoes-finais-e-transitorias-;
   IPEA cita el art. 43 como base de la gratuidad: https://repositorio.ipea.gov.br/server/api/core/bitstreams/5427e298-223b-4e66-ac16-b6d45686f9b2/content).
   "Universal" sale del "acesso universal e igualitário" del art. 196.
4. **Perú: sistema en varias piezas (EsSalud para trabajadores en planilla y sus familias, contributivo; SIS para quien no tiene otro
   seguro; sanidades de militares y policías; clínicas privadas), cada una con sus hospitales y su financiamiento.**
   Banco Mundial, https://documents1.worldbank.org/curated/en/099062123174137305/pdf/P17782204c0a3a0900ab500da7cac2fb8c7.pdf →
   EsSalud responde al Ministerio de Trabajo, la sanidad policial al Ministerio del Interior y la de las FF. AA. al de Defensa;
   Alcalde-Rabanal et al., "Sistema de salud de Perú", Salud Pública de México 2011, https://scielosp.org/pdf/spm/2011.v53suppl2/s243-s254/es
   → subsistemas SIS, EsSalud, sanidades de FF. AA. y PNP, y sector privado; SIS no contributivo, EsSalud con aportes ligados al
   empleo; gob.pe → SIS exige "No contar con otro seguro de salud" (https://www.gob.pe/130-planes-del-seguro-integral-de-salud-sis).
   (No se cita a la OCDE, aunque su estudio de 2025 dice lo mismo.)
5. **Noviembre de 2019: un decreto de urgencia abre el SIS a toda persona residente sin seguro** (su art. 2.1 "autoriza a la IAFAS-SIS a afiliar"; no afilió a todos automáticamente). DU 017-2019, promulgado el
   27-11 y publicado el 28-11-2019 (verificado en el encargo: informe del Congreso sobre el DU 017-2019; La República 29-11-2019).
   Plan vigente: https://www.gob.pe/institucion/sis/pages/8970-afiliarte-al-sis-para-todos → "permite a todas las personas que viven
   en el país, y que no cuenten con un seguro de salud, afiliarse al SIS sin importar su condición socioeconómica".
   Texto del DU: https://lpderecho.pe/decreto-urgencia-establece-medidas-cobertura-universal-salud/ · Andina:
   https://andina.pe/ingles/noticia-gobierno-autoriza-al-sis-afiliar-a-todo-peruano-no-cuente-seguro-salud-845873.aspx
6. **"Tres meses antes del primer caso"**: primer caso confirmado el 06-03-2020 (Vizcarra, mensaje a la nación).
   https://andina.pe/agencia/noticia-presidente-vizcarra-confirma-primer-caso-coronavirus-el-peru-787293.aspx ·
   https://elperuano.pe/noticia/90707-presidente-pide-a-la-poblacion-mantener-la-calma-al-confirmar-primer-caso-de-coronavirus-en-el-peru
   28-11-2019 → 06-03-2020 = 3 meses y 8 días.
7. **Lima 2020 y 2021: colas afuera de las plantas de oxígeno, con gente que duerme en la calle, para recargar balones de enfermos en casa.** Verificado en el
   encargo (La República, Gestión, RPP); gente durmiendo en la calle en San Juan de Lurigancho: https://canaln.pe/amp/actualidad/san-juan-lurigancho-ciudadanos-duermen-calle-poder-conseguir-oxigeno-gratuito-n431602 · https://larepublica.pe/sociedad/2021/03/11/ves-se-registran-largas-colas-para-recarga-de-oxigeno-medicinal. Se dice "plantas de oxígeno" y no "que venden" (muchas recargaban gratis). Sin cifras ni nombres.
8. **31-05-2021: el gobierno revisa con nuevos criterios su conteo de muertes por COVID; Perú pasa a la tasa por habitante más alta
   del mundo.** https://andina.pe/agencia/noticia-pcm-numero-fallecidos-covid19-el-peru-supera-los-180000-847351.aspx → grupo de
   trabajo técnico de la PCM, 180.764 muertes del 01-03-2020 al 22-05-2021, siete criterios técnicos
   (https://elperuano.pe/noticia/121782-bermudez-cifra-de-fallecidos-por-la-pandemia-es-dolorosa-pero-nos-permitira-cumplir-mejor-como-estado);
   https://cnnespanol.cnn.com/2021/05/31/peru-muertes-covid-19-revision-orix y Al Jazeera (31-05-2021) → tasa per cápita más alta del mundo.
   "Tuvo que revisar el conteo de sus muertos" (significado) se apoya en esta revisión.
9. **14-01-2021: se acabó el oxígeno en varios hospitales de Manaos; hubo pacientes trasladados a otros estados.**
   https://www2.senado.leg.br/jspui/bitstream/id/596214/1/noticia.html ·
   https://diariodonordeste.verdesmares.com.br/ultima-hora/pais/oxigenio-acaba-em-hospitais-de-manaus-sob-explosao-de-casos-de-covid-19-1.3033372
   → "o estoque de oxigênio acabou em vários hospitais de Manaus na quinta-feira (14)";
   https://www.cnnbrasil.com.br/saude/amazonas-pede-para-transferir-60-bebes-prematuros/ → el 15-01 el Amazonas pide trasladar
   60 prematuros y otros 235 pacientes a otros estados. Las cifras de muertos varían entre fuentes: la voz no da número.
10. **Brasil y Perú son vecinos con frontera en la Amazonía; Manaos e Iquitos están en la cuenca amazónica.** Geografía (mapa
    Natural Earth del propio video). Iquitos está sobre el Amazonas; Manaos, en la confluencia del Negro con el Solimões: por eso
    la voz dice "la misma cuenca" y no "el mismo río".
11. **Qué mide la esperanza de vida al nacer ("si todo siguiera como en el año en que nace"; "refleja las muertes de cada año").**
    Definición WDI de SP.DYN.LE00.IN: "number of years a newborn infant would live if prevailing patterns of mortality at the time
    of its birth were to stay the same throughout its life", https://data.worldbank.org/indicator/SP.DYN.LE00.IN. Es una medida de
    período: por eso rebota en 2022 cuando baja la mortalidad (la voz lo explica en primera persona).
12. **El gasto corriente en salud suma lo público y lo privado.** Definición WDI de SH.XPD.CHEX.PC.CD (gasto corriente en bienes
    y servicios de salud de cada año, de todas las fuentes de financiamiento: gobierno, seguros, bolsillo, externas),
    https://data.worldbank.org/indicator/SH.XPD.CHEX.PC.CD.
13. **`siguiente` = largo ya publicado el jue 31-12-2026, "Perú tiene TLC con EE. UU. y Ecuador no. ¿Quién ganó?"** (orden del
    coordinador tras la ronda 1; §3 fila 8 manda apuntar a un largo publicado si el próximo no está decidido). El pedido de
    suscripción ya no promete un largo concreto: nombra la decisión de cada país (la salud en la Constitución de Brasil, art. 196;
    el sistema peruano repartido, hecho 4) y lo que es la serie (vecinos, una decisión, el resultado en datos).

## Cifras recalculables
Las 55 cifras del largo y las 5 del Short (incluida la del gancho) se recalculan con `verificar-cifras` contra la caché WDI
(SH.XPD.CHEX.PC.CD, SP.DYN.LE00.IN, SP.DYN.IMRT.IN, NY.GDP.PCAP.CD, SP.POP.TOTL, PA.NUS.FCRF, SI.POV.GINI, SI.POV.UMIC;
caché consultada 2026-11-25). Las únicas con tolerancia ampliada (10 %) son las dos diferencias pequeñas del rebote 2019→2022
(+0,56 y −0,94 años); el desvío real es 0,2 % y 0,3 %.

## Pendiente de cierre
- **Fotos sin elegir**: Commons no responde desde esta sesión. Las 5 fotos de escena y las 2 del gancho/promesa van solo con
  `busqueda` + `alternativas` (sin `archivo`). El `pie` describe el sujeto buscado; si `preparar-tesis` elige otra foto, revisar
  el pie. La de la escena de las colas de oxígeno es el Hospital Rebagliati (no hay foto libre conocida de las colas).
- **Art. 43 y art. 196**: los textos oficiales (planalto.gov.br, camara.leg.br) no se pudieron abrir; las citas salen de copias
  oficiales de otros organismos (Cofen) y de resultados de búsqueda.

## Anticipo bebés

Guion: `contenido/guiones/2026-12-24-grafico-brasil-peru-bebes-trailer.json` (vie 01-01-2027 13:00 Chile, anticipo del largo
del dom 03-01-2027, 17:00 Lima / 19:00 Chile; `enlaceLargo` = `pendiente-tesis-brasil-peru-salud`). Reemplaza al anticipo de
`contenido/reserva/grafico-brasil-peru-salud-trailer.json` (r1 falló por Verdad, r2 por B7). Verificado el 24-12-2026 solo con la
caché de `contenido/datos/wdi/` (consultada el 25-11-2026), sin red al Banco Mundial.

- **Ángulo nuevo, mortalidad infantil (`SP.DYN.IMRT.IN`, por mil nacidos vivos)**: 1990 Perú 60,0 / Brasil 51,9 (voz: "sesenta
  de cada mil bebés", "unos cincuenta y dos"); 2024 Perú 11,0 / Brasil 12,3 ("once contra algo más de doce").
- **Año del cruce, comprobado año por año** (Perú / Brasil): 2014 14,2 / 14,0; 2015 13,8 / 13,7; **2016 13,4 / 14,6** (Perú pasa
  por debajo; razón 0,918); 2017 13,1 / 13,3; 2018 12,8 / 13,1; 2019 12,5 / 12,9; 2020 12,2 / 12,8; 2021 11,9 / 12,7; 2022
  11,6 / 12,6; 2023 11,3 / 12,4; 2024 11,0 / 12,3. "Ahí se queda, también en la pandemia" se cumple en todos los años con dato.
  Ojo: el cruce de 2016 coincide con un salto puntual de Brasil (13,7 → 14,6); la voz no le atribuye causa. Son estimaciones
  modeladas (grupo interagencial de la ONU publicado por el Banco Mundial), por eso la descripción dice "la estimación de 2024".
- **Gasto (`SH.XPD.CHEX.PC.CD`, dólares corrientes)**: 2023 Brasil 1.009,8 / Perú 445,5; voz "unos mil diez dólares corrientes" y
  "unos cuatrocientos cuarenta y seis"; gancho "menos de la mitad" = Perú / Brasil 0,441.
- **Sin causalidad**: el remate deja la pregunta abierta ("¿El dinero lo explica todo?"); sin consejo médico, sin burla ni orgullo.
- **B7**: título ("Perú perdía más bebés que Brasil. ¿Qué cambió?", 46 c), descripción y voz escritos de cero frente al largo
  (el largo dice "de cada mil nacidos en Perú, morían 60 antes de cumplir un año" y "Y el orden se dio vuelta. En 2024, la
  estimación es de 11 en Perú y unos 12 en Brasil": ninguna de esas frases se repite).
- **Máquinas**: `verificar-cifras` TODAS LAS CIFRAS CUADRAN (8/8, desvío máx. 0,3 %); `--revisar` sin problemas; 112 palabras
  habladas; `preparar-grafico` 47,8 s (voz estimada 43,8 s a 0,38 s/palabra).

# Verificación: grafico-peru-dominicana-turismo (31-12-2026)

Guion: `contenido/guiones/2026-12-31-peru-dominicana-turismo.json`. Ranura propuesta: lunes 04-01-2027 13:00 (Short de dato).

## Por qué no se usó WDI ST.INT.ARVL (que está en caché)

La propuesta inicial era WDI ST.INT.ARVL 2019: Perú 5.275.000 y Rep. Dominicana 7.550.000. Las dos cifras miden cosas distintas:
- **Rep. Dominicana 7.550.000** = 6.446.036 no residentes por vía aérea + 1.103.898 llegados por vía marítima (cruceros), según el
  Banco Central (6.446.036 + 1.103.898 = 7.549.934). O sea, incluye a los pasajeros de cruceros.
- **Perú 5.275.000** = visitantes (turistas que pernoctan + excursionistas del día). El MINCETUR dice que los 4.157.469 visitantes de
  2025 son el 78,8 % de 2019, o sea unos 5,28 millones en 2019, mientras que los **turistas** de 2019 fueron 4.371.787.

Por eso el guion usa cifras oficiales `manual` de turistas que pasan la noche, comparables: RD llegadas por avión de no residentes
(sin cruceros; incluye a dominicanos que viven afuera) y Perú turistas internacionales (sin excursionistas; incluye a peruanos que viven
afuera, definición del INEI). Esa definición es más estricta para RD (deja fuera a sus cruceristas y a quien llega por tierra) y
la paradoja se mantiene igual. La serie de WDI llega solo a 2020, así que tampoco sirve para el "hoy".

## Cifras recalculables (verificar-cifras, exit 0, 9/9)

- Manual `turistas-internacionales-2019-2025` (millones): RD 2019 6,446036 · 2025 8,860709; Perú 2019 4,371787 · 2025 3,416464.
  Razón 2025 = 2,594 ("más del doble"); razón 2019 = 1,474 ("casi una vez y media"); RD +37,5 % ("más de un tercio"); Perú −21,9 % ("22 % menos").
- WDI SP.POP.TOTL 2025 (caché): RD 11.520.487, Perú 34.576.665; razón 0,333 ("un tercio de la gente").

## Afirmaciones con fuente

| Afirmación | Fuente | Fragmento que la respalda |
|---|---|---|
| RD 2025: 8.860.709 llegadas de no residentes por vía aérea (1.518.964 dominicanos no residentes, 17,1 %) | https://cdn.bancentral.gov.do/documents/publicaciones-economicas/informe-del-flujo-turistico/documents/informe_turistico2025-12.pdf | BCRD, informe del flujo turístico dic. 2025: "La llegada de pasajeros no residentes por los diferentes aeropuertos internacionales del país alcanzó un total de 8,860,709 turistas al cierre de 2025", +3,8 % frente a 2024; "el restante 17.1 % fueron dominicanos no residentes (1,518,964 pasajeros)". Leído vía buscador (el host no resuelve desde este entorno) |
| RD 2019: 6.446.036 no residentes por vía aérea, −1,9 % (122.852 menos que 2018) | https://cdn.bancentral.gov.do/documents/publicaciones-economicas/informe-del-flujo-turistico/documents/informe_turistico2019-12.pdf ; https://infoturdominicano.com/rd/republica-dominicana-recibe-en-el-2019-a-6-4-millones-de-pasajeros-no-residentes-1-9-con-respecto-al-2018/ | BCRD dic. 2019: 6,446,036 pasajeros no residentes por vía aérea, 122,852 menos que 2018 (−1,9 %); 2018 = 6,568,888 |
| RD 2019: 1.103.898 llegadas por vía marítima (por eso "sin contar cruceros") | https://eldinero.com.do/?p=79918 | "La llegada de turistas vía marítima pasó de 804,185 en 2016 a 1,103,898 en 2019" (cifra del BCRD) |
| Perú 2025: 3.416.464 turistas internacionales (más 741.005 excursionistas = 4.157.469 visitantes); +4,9 % en turistas; 78,1 % de 2019 | https://elperuano.pe/noticia/287183-ministra-mera-peru-recibio-4-157-469-visitantes-internacionales-al-cierre-de-2025 ; https://elcomercio.pe/economia/peru/mincetur-peru-recibio-4157469-visitantes-internacionales-al-cierre-de-2025-l-ultimas-noticia/ | MINCETUR (vía El Peruano, diario oficial): "al cierre del 2025, el Perú recibió 4.157.469 de visitantes internacionales"; "Del total, 3.416.464 correspondieron a turistas y 741.005 a excursionistas"; "recuperación del 78,1 % frente a la cifra del año 2019" (3.416.464 / 4.371.787 = 78,1 %, cuadra) |
| Perú 2019: 4.371.787 turistas internacionales (−1,1 % vs 2018: 4.419.430); turista internacional = extranjeros + peruanos residentes en el exterior | https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1758/cap22/cap22.pdf ; https://cdn.www.gob.pe/uploads/document/file/536906/Reporte_Mensual_de_Turismo_Enero_2020.pdf | INEI, Compendio cap. 22 (datos MINCETUR): 2019 = 4.371.787; 2018 = 4.419.430; definición que incluye a peruanos que viven en el exterior. PROMPERÚ, Perfil del Turista Extranjero 2019: "4.37 (−1 % vs. 2018) millones de llegadas" |
| Machu Picchu está en Perú | hecho de conocimiento común; https://www.gob.pe/institucion/mincetur/noticias/1160481-santuario-historico-de-machupicchu-fue-el-destino-turistico-mas-visitado-del-peru-en-el-primer-bimestre-de-2025 | MINCETUR: "Santuario Histórico de Machupicchu fue el destino turístico más visitado del Perú" |

## Límites del entorno

WebFetch no resolvió cdn.bancentral.gov.do, elperuano.pe ni acento.com.do (hosts fuera de la red permitida de la sesión): las cifras se
leyeron en los fragmentos del buscador que citan esos documentos, y cada una coincide en al menos dos fuentes o cuadra con un control aritmético
(7.549.934 ≈ WDI 7.550.000; 78,1 % = 3.416.464 / 4.371.787; −1,9 % = 122.852 / 6.568.888). Un revisor con acceso a esos hosts
puede abrir los PDF del BCRD para cerrar la verificación con la fuente primaria.

## Matiz causal

La voz no dice por qué pasa. El remate pregunta "¿Por qué crees que pasa?" y la descripción nombra factores sin atribuir causa
(distancia a EE. UU. y Europa, vuelos, tipo de viaje, lo ocurrido en cada país desde 2020).

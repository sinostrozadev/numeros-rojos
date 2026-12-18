# Verificación — "México duplicó su sueldo mínimo y Perú no. ¿Quién ganó?" (2026-12-18)

Guion: `contenido/guiones/2026-12-18-tesis-mexico-peru-minimo.json` (fuente: `contenido/fuentes-guion/mexico-peru-minimo.py`).
Tráiler: `contenido/guiones/2026-12-18-grafico-mexico-peru-minimo-trailer.json`.
Las cifras con dataset WDI las recalcula `scripts/verificar-cifras.mts` (62/62 OK). Aquí va lo que NO se recalcula solo.

## El título, al pie de la letra
- "México duplicó su sueldo mínimo": nominal 88,36 → 278,80 pesos/día (2018→2025) = ×3,16; descontado el IPC del Banco
  Mundial (FP.CPI.TOTL, 136,58 → 191,46 = ×1,402) = **×2,25 real**. Duplicó en términos reales (y triplicó en nominal). ✓
- "y Perú no": 930 → 1.130 soles (2018→2025) = ×1,215 nominal; IPC ×1,299 → **×0,935 real (−6,5 %)**. Con la subida a
  1.230 (oct. 2026) el nominal 2018→2026 es ×1,32; aun con IPC de 2026 aprox. al nivel de 2018 en términos reales, lejos de duplicar. ✓

## Montos oficiales
| Hecho | Fuente |
|---|---|
| México 2018: 88,36 pesos/día (vigente desde 1-XII-2017, zona única) | CONASAMI, gob.mx: https://www.gob.mx/cms/uploads/attachment/file/294170/X-SalariosMinimos-enero2018.pdf |
| México 2019 102,68 · 2020 123,22 · 2021 141,70 · 2022 172,87 · 2023 207,44 · 2024 248,93 · 2025 278,80 (zona general / resto del país; vigencia 1 de enero, DOF de diciembre previo) | Tabla DOF 1986–2025 (IDC Online): https://idconline.mx/laboral/2024/12/19/salarios-minimos-1986-2025 ; coherente con cada resolución anual |
| México 2026: 315,04 pesos/día (+13 %), resto del país, vigente 1-I-2026 | DOF, resolución CONASAMI: https://dof.gob.mx/nota_detalle_popup.php?codigo=5775534 |
| México 2027: 348,12 pesos/día (+10,5 %), anunciado 7-XII-2026; frontera 440,87 → 462,91 | CONASAMI: https://www.gob.mx/conasami/prensa/salario-minimo-aumenta-10-5-en-2027-y-alcanza-10-588-pesos-mensuales-avanza-la-recuperacion-del-poder-adquisitivo-442558 |
| "Su alza más chica desde 2019": 2019 16,2 %, 2020 20,0, 2021 15,0, 2022 22,0, 2023 20,0, 2024 20,0, 2025 12,0, 2026 13,0, 2027 10,5 → 10,5 es la menor desde 2019 ✓ | cálculo sobre la serie de arriba |
| 17-XII-2018: anuncio en Palacio Nacional, +16,21 % (88,36 → 102,68) y frontera norte 176,72 (el doble) desde 1-I-2019; el gobierno dijo que se consultó con Banxico | Expansión: https://politica.expansion.mx/mexico/2018/12/17/el-salario-minimo-subira-a-102-68-pesos-en-2019 ; https://expansion.mx/economia/2018/12/17/el-aumento-a-salario-minimo-se-consulto-con-banxico-para-evitar-inflacion-amlo ; Littler: https://www.littler.com/publication-press/publication/mexico-aumenta-el-salario-minimo-general-y-crea-una-nueva-zona |
| "La más grande en más de veinte años" (El Universal: la más alta en 23 años; Noticias Caracol: en 25) | https://www.eluniversal.com.mx/nacion/empujon-al-salario-minimo-el-mas-importante-en-23-anos/ |
| CONASAMI convierte a mes con 30,4 días (315,04 × 30,4 = 9.582,47; 348,12 × 30,4 = 10.588,65 que publica la CONASAMI) | comunicado CONASAMI 2027 (arriba) |
| Consejo de Representantes de la CONASAMI (tripartito: gobierno, empresas, sindicatos) fija cada diciembre | https://www.gob.mx/stps/prensa/consejo-de-representantes-de-la-conasami-se-instala-en-sesion-permanente-para-definir-los-salarios-minimos-de-2027-441793 |
| Perú: RMV S/ 930 desde 1-IV-2018 (DS 004-2018-TR) | https://busquedas.elperuano.pe/dispositivo/NL/1629081-2 ; Gestión (cuatro años sin cambio) |
| Perú: S/ 930 → S/ 1.025 desde 1-V-2022 (DS 003-2022-TR) | https://www.gob.pe/institucion/mtpe/noticias/597306-gobierno-aumento-el-sueldo-minimo-a-s-1-025 |
| Perú: S/ 1.025 → S/ 1.130 desde 1-I-2025 (DS 006-2024-TR, El Peruano 28-XII-2024) | https://elperuano.pe/noticia/260831-remuneracion-minima-vital-sube-a-1130-soles-a-partir-del-1-enero-de-2025 |
| Perú: DS 015-2026-TR (28-IX-2026): +S/ 170 en dos tramos; S/ 1.230 desde 1-X-2026; segundo tramo de S/ 70 hasta S/ 1.300 por otro decreto (fecha sin fijar: "primer semestre 2027" / "tras El Niño") → el guion dice "el decreto promete otros 70 para llegar a 1.300", sin fecha | https://www.gob.pe/institucion/mtpe/normas-legales/8691054-015-2026-tr ; https://elperuano.pe/noticia/305663-gobierno-oficializa-incremento-de-la-remuneracion-minima-vital-a-s-1300-en-dos-tramos |
| "En Lima, el mínimo llevaba ocho meses en 930 soles" (1-IV → 17-XII-2018 = 8,5 meses) "y ahí se quedaría cuatro años" (hasta 1-V-2022) | DS arriba |

## Otros hechos
| Hecho | Fuente |
|---|---|
| Desde 2020 la pensión no contributiva para adultos mayores está en el art. 4 de la Constitución (DOF 8-V-2020) | https://www.scjn.gob.mx/sites/default/files/cpeum/decretos_reformas/2020-05/08052020.pdf |
| Línea de pobreza US$ 8,30/día (PPA 2021), Banco Mundial, actualización de junio de 2025 | https://www.worldbank.org/en/news/factsheet/2025/06/05/june-2025-global-poverty-update-fact-sheet (declarada como `manual` en el guion) |
| Perú 2023: la economía se achica (WDI NY.GDP.MKTP.KD.ZG −0,35 %); protestas en el sur (dic. 2022–2023) y El Niño costero 2023 | WDI; contexto conocido (BCRP Reporte de Inflación 2023) — el revisor puede pedir la URL del BCRP |
| SL.UEM.TOTL.ZS y SL.EMP.VULN.ZS son estimaciones modeladas de la OIT (la voz lo dice) | https://data.worldbank.org/indicator/SL.UEM.TOTL.ZS |

## Series de cálculo propio (manual, reproducibles)
- **Dólares/mes** = (México: diario × 30,4; Perú: mensual) / PA.NUS.FCRF (promedio anual, WDI caché 2026-11-07).
  2018: MEX 88,36×30,4/19,2443 = 139,6 · PER 930/3,2866 = 283,0. 2023: 355,1 vs 273,8 (cruce). 2025: 440,6 vs 316,8.
- **Índice real (2018 = 100)** = (monto/monto 2018)/(FP.CPI.TOTL/FP.CPI.TOTL 2018)×100. 2025: MEX 225,1 · PER 93,5; PER mínimo 86,1 (2024).
- Matiz dicho en voz: el cruce en dólares depende del tipo de cambio (peso fuerte en 2023–2024); la medida real también la gana México.

## Causalidad (B5)
- La voz no atribuye la baja de pobreza al mínimo: "coincidió con", "los datos no separan cuánto puso cada cosa", y nombra
  remesas y pensión de adultos mayores. La inflación: "no se puede separar cuánto de esa diferencia puso el mínimo".
- Desempleo de Perú: sube con la pandemia y la recesión de 2023; la voz no lo atribuye al mínimo.

## Fotos (Commons; licencias revisadas en la API el 2026-12-18 cuando respondió)
Plaza San Martín, Lima (CC BY 2.0) · Mercado Central de Lima 07 y 11 (CC BY-SA 4.0) · San Ysidro Border Crossing (CC BY-SA 3.0) ·
People sale on Mercado J / Puesto en el Mercado de Jamaica (CC BY-SA 4.0) · Lima skyline Miraflores (ya usada en Perú–Bolivia).
Palacio Nacional: `File:Fachada del Palacio Nacional, Ciudad de México 01.jpg` (CC BY-SA 4.0) + alternativas `…02.jpg` y `File:Palacio Nacional Ciudad de México.jpg` (CC BY-SA 4.0); las miniaturas de 1920 px bajan con curl (HTTP 200), pero el fetch de Node dio "fetch failed" el 18-12 → en local el gancho cae al visual siguiente; la nube reintenta. Plaza San Martín resolvió por búsqueda a "Iglesia de Santo Domingo, Lima" (CC BY-SA 4.0).

#!/usr/bin/env python3
"""Arma el largo México–Perú: sueldo mínimo (En Números Rojos). Molde: peru-bolivia.py.
   python3 contenido/fuentes-guion/mexico-peru-minimo.py > contenido/guiones/2026-12-18-tesis-mexico-peru-minimo.json
   Verificación de los hechos no recalculables: contenido/verificaciones/mexico-peru-minimo.md"""
import json, re, sys

ID = 'pendiente-tesis-mexico-peru-minimo'
M, P = 'MEX', 'PER'

def wdi(ind, paises, etiqueta, unidad, desde=None, hasta=None):
    d = {'fuente': 'wdi', 'indicador': ind, 'paises': paises, 'etiqueta': etiqueta, 'unidad': unidad}
    if desde: d['desde'] = desde
    if hasta: d['hasta'] = hasta
    return d

def manual(ind, paises, etiqueta, unidad, valores, fuenteTexto, fuenteUrl, desde=None, hasta=None):
    d = {'fuente': 'manual', 'indicador': ind, 'paises': paises, 'etiqueta': etiqueta, 'unidad': unidad,
         'valores': valores, 'fuenteTexto': fuenteTexto, 'fuenteUrl': fuenteUrl}
    if desde: d['desde'] = desde
    if hasta: d['hasta'] = hasta
    return d

def cifra(texto, valor, datos, op, pais=None, paisB=None, anio=None, anioB=None, tol=None):
    c = {'datos': datos, 'operacion': op}
    for k, v in (('pais', pais), ('paisB', paisB), ('anio', anio), ('anioB', anioB)):
        if v is not None: c[k] = v
    out = {'texto': texto, 'valor': valor, 'calculo': c}
    if tol is not None: out['tolerancia'] = tol
    return out

def foto(archivo, busqueda, pie=None, dice=None, sangrado=True, alternativas=None):
    v = {'tipo': 'foto', 'busqueda': busqueda, 'archivo': archivo}
    if alternativas: v['alternativas'] = alternativas
    if pie: v['pie'] = pie
    if sangrado: v['sangrado'] = True
    if dice: v['dice'] = dice
    return v

def mapa(destacar, zoom=None, centro=None, etiquetas=None, acercar=False, dice=None, viaje=None):
    v = {'tipo': 'mapa', 'destacar': destacar}
    if zoom: v['zoom'] = zoom
    if centro: v['centro'] = centro
    if etiquetas: v['etiquetas'] = [{'texto': t, 'en': e} for t, e in etiquetas]
    if acercar: v['acercar'] = True
    if dice: v['dice'] = dice
    if viaje: v['viaje'] = viaje
    return v

def iconos(items, titulo=None, dice=None):
    v = {'tipo': 'iconos', 'items': [dict(zip(('icono', 'texto', 'dice', 'marca'), it)) if len(it) == 4 else dict(zip(('icono', 'texto', 'dice'), it)) for it in items]}
    if titulo: v['titulo'] = titulo
    if dice: v['dice'] = dice
    return v

def esc(tipo, texto, **k):
    e = {'tipo': tipo, 'texto': texto}
    e.update({a: b for a, b in k.items() if b is not None})
    return e

def graf(tipo, titulo, datos, dice, destacar=None, anotaciones=None, formato=None):
    g = {'tipo': tipo, 'titulo': titulo, 'datos': datos}
    if destacar: g['destacar'] = destacar
    if anotaciones: g['anotaciones'] = [dict(zip(('anio', 'texto', 'dice'), a)) if len(a) == 3 else dict(zip(('anio', 'texto'), a)) for a in anotaciones]
    if formato: g['formato'] = formato
    g['dice'] = dice
    return g

USD = {'prefijo': 'US$ ', 'decimales': 0}
PCT = {'sufijo': ' %', 'decimales': 1}
PCT0 = {'sufijo': ' %', 'decimales': 0}
CDMX, LIMA, TIJ = ('Ciudad de México', [-99.13, 19.43]), ('Lima', [-77.03, -12.05]), ('Tijuana', [-117.04, 32.51])
CENTRO2 = [-88.0, 4.0]

# ------------------------------------------------------------------ datos
URL_CONASAMI = 'https://www.gob.mx/conasami/prensa/salario-minimo-aumenta-10-5-en-2027-y-alcanza-10-588-pesos-mensuales-avanza-la-recuperacion-del-poder-adquisitivo-442558'
URL_MTPE = 'https://www.gob.pe/institucion/mtpe/normas-legales/8691054-015-2026-tr'
MX_VAL = [[2018, 88.36], [2019, 102.68], [2020, 123.22], [2021, 141.70], [2022, 172.87], [2023, 207.44], [2024, 248.93], [2025, 278.80], [2026, 315.04], [2027, 348.12]]
PE_VAL = [[2018, 930], [2019, 930], [2020, 930], [2021, 930], [2022, 1025], [2023, 1025], [2024, 1025], [2025, 1130], [2026, 1230]]
MXMIN = manual('salario-minimo-mexico', [M], 'Salario mínimo general de México (pesos por día)', 'pesos/día', {M: MX_VAL},
               'CONASAMI: salario mínimo general diario, resoluciones 2018–2027 (DOF)', URL_CONASAMI)
PEMIN = manual('rmv-peru', [P], 'Remuneración mínima vital de Perú (soles al mes, vigente a fin de año)', 'soles/mes', {P: PE_VAL},
               'MTPE: remuneración mínima vital, DS 004-2018-TR, 003-2022-TR, 006-2024-TR y 015-2026-TR', URL_MTPE)
MXFRONT = manual('salario-minimo-frontera-mexico', [M], 'Salario mínimo en la frontera norte de México (pesos por día)', 'pesos/día',
                 {M: [[2018, 88.36], [2019, 176.72]]}, 'CONASAMI: resolución del 17-XII-2018 (DOF 26-XII-2018), Zona Libre de la Frontera Norte', 'https://www.gob.mx/conasami/documentos/evolucion-del-salario-minimo')

# Cálculo propio, reproducible con contenido/verificaciones/mexico-peru-minimo.md:
#  dólares = (México: diario × 30,4 días, convención de la CONASAMI; Perú: mensual) / tipo de cambio oficial promedio del año (WDI PA.NUS.FCRF)
#  índice real = (monto del año / monto de 2018) / (IPC del año / IPC de 2018) × 100, con WDI FP.CPI.TOTL
USD_VAL = {M: [[2018, 139.6], [2019, 162.0], [2020, 174.3], [2021, 212.5], [2022, 261.1], [2023, 355.1], [2024, 413.4], [2025, 440.6]],
           P: [[2018, 283.0], [2019, 278.7], [2020, 266.1], [2021, 239.7], [2022, 267.3], [2023, 273.8], [2024, 273.2], [2025, 316.8]]}
REAL_VAL = {M: [[2018, 100.0], [2019, 112.1], [2020, 130.1], [2021, 141.6], [2022, 160.1], [2023, 182.1], [2024, 208.6], [2025, 225.1]],
            P: [[2018, 100.0], [2019, 97.8], [2020, 95.9], [2021, 91.9], [2022, 93.5], [2023, 87.9], [2024, 86.1], [2025, 93.5]]}
DOL = manual('salario-minimo-en-dolares', [P, M], 'Sueldo mínimo al mes, en dólares al tipo de cambio de cada año', 'US$/mes', USD_VAL,
             'Cálculo propio: montos de CONASAMI y MTPE; tipo de cambio Banco Mundial (PA.NUS.FCRF)', 'https://data.worldbank.org/indicator/PA.NUS.FCRF')
REAL = manual('salario-minimo-real', [M, P], 'Poder de compra del sueldo mínimo (2018 = 100)', 'índice', REAL_VAL,
              'Cálculo propio: montos de CONASAMI y MTPE deflactados con Banco Mundial (FP.CPI.TOTL)', 'https://data.worldbank.org/indicator/FP.CPI.TOTL')

POB = wdi('SP.POP.TOTL', [M, P], 'Población', 'personas', 2018, 2025)
DESEMP = wdi('SL.UEM.TOTL.ZS', [M, P], 'Desempleo (% de la fuerza laboral, estimación OIT)', '%', 2015, 2025)
VULN = lambda a, b: wdi('SL.EMP.VULN.ZS', [P, M], 'Trabajo por cuenta propia o familiar sin sueldo (% del empleo)', '%', a, b)
IPC = wdi('FP.CPI.TOTL.ZG', [M, P], 'Inflación (precios al consumidor, % anual)', '%', 2019, 2025)
POBR = lambda a, b: wdi('SI.POV.UMIC', [M, P], 'Pobreza (US$ 8,30/día, PPA 2021)', '% de la población', a, b)
GINI = wdi('SI.POV.GINI', [M, P], 'Índice de Gini (0 = igualdad total)', '0–100', 2014, 2024)
REMESAS = wdi('BX.TRF.PWKR.DT.GD.ZS', [M, P], 'Remesas recibidas (% de la economía)', '%', 2014, 2025)
POBN = wdi('SI.POV.NAHC', [P], 'Perú: pobreza con su línea nacional (INEI)', '% de la población', 2015, 2025)
CONS = wdi('NE.CON.PRVT.PC.KD', [P, M], 'Consumo de los hogares por persona (US$ de 2015)', 'US$', 2018, 2025)
CONSI = manual('consumo-por-persona-indice', [P, M], 'Consumo de los hogares por persona (2018 = 100)', 'índice',
               {P: [[2018, 100.0], [2019, 101.5], [2020, 90.4], [2021, 100.8], [2022, 103.4], [2023, 102.4], [2024, 103.9], [2025, 106.3]],
                M: [[2018, 100.0], [2019, 99.9], [2020, 89.4], [2021, 96.3], [2022, 100.2], [2023, 103.4], [2024, 105.2], [2025, 105.4]]},
               'Cálculo propio con Banco Mundial, WDI (NE.CON.PRVT.PC.KD), CC BY 4.0', 'https://data.worldbank.org/indicator/NE.CON.PRVT.PC.KD')
DOL18 = dict(DOL, desde=2018, hasta=2018)
MX26 = dict(MXMIN, hasta=2026)
PE25 = dict(PEMIN, hasta=2025)
PPA = wdi('NY.GDP.PCAP.PP.KD', [M, P], 'Producción por persona (PPA, US$ internacionales de 2021)', 'US$', 2014, 2025)

# ------------------------------------------------------------------ gancho y promesa
gancho = {
    'texto': ('Palacio Nacional, Ciudad de México, 17 de diciembre de 2018. El nuevo gobierno anuncia que el salario mínimo sube 16 % en enero. '
              'En Lima, el mínimo llevaba ocho meses en 930 soles, y ahí se quedaría cuatro años. '
              'En 2025, el mínimo mexicano rendía más del doble que en 2018. El peruano, un poco menos que en 2018, aunque lo subieron dos veces. ¿Quién ganó?'),
    'rotulo': 'CIUDAD DE MÉXICO, 2018',
    'visuales': [
        foto('File:Fachada del Palacio Nacional, Ciudad de México 01.jpg', 'Palacio Nacional Ciudad de Mexico fachada',
             alternativas=['File:Fachada del Palacio Nacional, Ciudad de México 02.jpg', 'File:Palacio Nacional Ciudad de México.jpg'], pie='Palacio Nacional, Ciudad de México'),
        foto('File:Plaza San Martín, Lima Peru.jpg', 'Plaza San Martin Lima', alternativas=['Lima historic centre', 'Centro de Lima Peru'],
             pie='Plaza San Martín, Lima', dice='Lima,'),
        mapa([M, P], zoom=1.6, centro=CENTRO2, etiquetas=[CDMX, LIMA], dice='2025,'),
    ],
    'cifras': [cifra('sube 16 %', 16.2, MXMIN, 'variacion', pais=M, anio=2018, anioB=2019),
               cifra('930 soles', 930, PEMIN, 'valor', pais=P, anio=2018),
               cifra('más del doble', 225.1, REAL, 'valor', pais=M, anio=2025),
               cifra('un poco menos', 93.5, REAL, 'valor', pais=P, anio=2025)],
}
promesa = ('Mi apuesta: el sueldo mínimo explica menos de lo que creen los dos bandos que discuten por él. '
           'Subirlo fuerte no dejó a México sin trabajo, pero tampoco lo hizo producir más. Y Perú, que lo subió menos que sus precios, gana en casillas que pocos miran. Lo pongo a prueba con los dos países, con la misma vara, de 2018 a 2025.')
promesaVisual = foto('File:Mercado Central de Lima 07.jpg', 'Mercado Central Lima', alternativas=['Lima market stalls', 'Mercado Central de Lima'],
                     pie='Mercado Central de Lima (2024)')

# ------------------------------------------------------------------ capítulo 1
cap1 = {'titulo': 'Dos sueldos mínimos, dos ritmos', 'escenas': [
    esc('planteamiento',
        'Primero, la escala. México tiene casi ciento treinta y dos millones de habitantes. Eso es casi cuatro veces Perú. Por eso no comparo economías enteras. Comparo el sueldo más bajo que la ley permite pagar en cada país. Es el piso de un trabajador con sueldo, y por eso es tan peleado en las dos capitales.',
        visual=mapa([M, P], zoom=1.6, centro=CENTRO2, etiquetas=[CDMX, LIMA], acercar=True),
        cifras=[cifra('casi ciento treinta y dos millones', 131946900, POB, 'valor', pais=M, anio=2025),
                cifra('casi cuatro veces Perú', 3.82, POB, 'razon', pais=M, paisB=P, anio=2025)]),
    esc('dato',
        'El punto de partida. Tomo los montos oficiales de cada gobierno y los paso a dólares con el tipo de cambio que publica el Banco Mundial. En 2018, el mínimo peruano daba unos 280 dólares al mes. El mexicano, unos 140. La mitad.',
        fuenteEnVoz=True,
        grafico=graf('comparacion', '2018: el sueldo mínimo en dólares', DOL18, 'partida.', destacar={'pais': P}, formato=USD),
        cifras=[cifra('unos 280 dólares al mes', 283.0, DOL, 'valor', pais=P, anio=2018),
                cifra('unos 140', 139.6, DOL, 'valor', pais=M, anio=2018),
                cifra('La mitad', 0.49, DOL, 'razon', pais=M, paisB=P, anio=2018)],
        ),
    esc('relato',
        'México empieza a subir. El alza de 2019 fue la más grande en más de veinte años, y no fue la última. Para 2020, 20 %. Para 2022, 22 %. Para 2023 y para 2024, otro 20 % cada año.',
        visual=iconos([('📈', '2020: +20 %', '2020,'), ('📈', '2022: +22 %', '2022,'), ('📈', '2023: +20 %', '2023'), ('📈', '2024: +20 %', '2024,')], titulo='México, cada diciembre'),
        cifras=[cifra('Para 2020, 20 %', 20.0, MXMIN, 'variacion', pais=M, anio=2019, anioB=2020),
                cifra('Para 2022, 22 %', 22.0, MXMIN, 'variacion', pais=M, anio=2021, anioB=2022),
                cifra('Para 2023', 20.0, MXMIN, 'variacion', pais=M, anio=2022, anioB=2023),
                cifra('otro 20 % cada año', 20.0, MXMIN, 'variacion', pais=M, anio=2023, anioB=2024)]),
    esc('relato',
        'En la frontera con Estados Unidos fue más lejos. En Tijuana y en las ciudades de la franja norte, el mínimo se duplicó de un día para otro en enero de 2019.',
        visual=foto('File:SanYsidroBorderCrossing.JPG', 'San Ysidro border crossing Tijuana', alternativas=['Tijuana border crossing', 'Tijuana San Ysidro'],
                    pie='Cruce de San Ysidro, Tijuana'),
        cifras=[cifra('se duplicó', 100.0, MXFRONT, 'variacion', pais=M, anio=2018, anioB=2019)],
        rotulo={'texto': 'FRONTERA: ×2', 'dice': 'duplicó'}),
    esc('dato',
        'En pesos, el salto se ve así. En 2018, el mínimo era de 88 pesos por día. En 2026 es de 315. La comisión que lo fija, la CONASAMI, lo multiplica por treinta días y fracción para sacar el sueldo del mes.',
        grafico=graf('area', 'México: sueldo mínimo por día, en pesos', MX26, 'pesos,', destacar={'pais': M, 'anio': 2026}, formato={'prefijo': '$ ', 'decimales': 0}),
        cifras=[cifra('88 pesos por día', 88.36, MXMIN, 'valor', pais=M, anio=2018),
                cifra('es de 315', 315.04, MXMIN, 'valor', pais=M, anio=2026)],
        rotulo={'texto': 'DE 88 A 315 PESOS', 'dice': '315.'}),
    esc('dato',
        'Perú va a otro ritmo. Su mínimo, que allá se llama remuneración mínima vital, queda en 930 soles desde abril de 2018. Sube a 1.025 en mayo de 2022 y a 1.130 en enero de 2025.',
        grafico=graf('area', 'Perú: sueldo mínimo en soles', PE25, 'ritmo.', destacar={'pais': P, 'anio': 2025}, formato={'prefijo': 'S/ ', 'decimales': 0}),
        cifras=[cifra('queda en 930 soles', 930, PEMIN, 'valor', pais=P, anio=2019),
                cifra('Sube a 1.025', 1025, PEMIN, 'valor', pais=P, anio=2022),
                cifra('a 1.130', 1130, PEMIN, 'valor', pais=P, anio=2025)]),
    esc('giro',
        'Pero un número más alto no dice cuánto rinde. Si le descuento a cada uno la inflación de su país, el mínimo mexicano de 2025 rinde dos veces y cuarto lo que rendía en 2018. El peruano, casi un 7 % menos.',
        grafico=graf('lineas', '¿Cuánto rinde el sueldo mínimo? (2018 = 100)', REAL, 'número', destacar={'pais': M, 'anio': 2025}, formato={'decimales': 0},
                     anotaciones=[(2025, 'México: ×2,25', 'cuarto'), (2024, 'Perú: bajo 2018', 'peruano,')]),
        cifras=[cifra('dos veces y cuarto', 225.1, REAL, 'valor', pais=M, anio=2025),
                cifra('casi un 7 % menos', -6.5, REAL, 'variacion', pais=P, anio=2018, anioB=2025)],
        sellos=[{'texto': '×2,25', 'pais': M, 'animo': 'feliz', 'dice': 'cuarto'}, {'texto': '−7 %', 'pais': P, 'animo': 'triste', 'dice': 'peruano,'}],
        mascota={'pose': 'sorpresa', 'bocadillo': '¿Más del doble?', 'dice': 'rinde.'}),
]}

# ------------------------------------------------------------------ capítulo 2
cap2 = {'titulo': '¿Subir el mínimo cuesta empleos?', 'escenas': [
    esc('planteamiento',
        'La advertencia de siempre: si el mínimo sube mucho, las empresas contratan menos, más gente trabaja en negro y los precios se disparan. México hizo la prueba más grande de la región.',
        visual=iconos([('📉', 'Menos contratos', 'contratan', 'no'), ('🧾', 'Más trabajo en negro', 'negro', 'no'), ('🏷️', 'Precios más altos', 'precios', 'no')], titulo='Lo que se temía')),
    esc('relato',
        'El día del anuncio, el gobierno dijo que la cifra se había conversado con el Banco de México para no empujar la inflación. Desde 2019, las alzas se fijan cada diciembre con empresarios y sindicatos en la misma comisión.',
        visual=iconos([('🏦', 'Lo vio el Banco de México', 'Banco'), ('🤝', 'Empresas y sindicatos', 'sindicatos'), ('📅', 'Cada diciembre', 'diciembre')], titulo='Cómo se fija en México')),
    esc('dato',
        'Empiezo por el desempleo. Son estimaciones de la Organización Internacional del Trabajo que recoge el Banco Mundial. En México era de 3,3 % en 2018 y de 2,7 % en 2025. En Perú, en esos mismos años, pasó de 3,5 % a 5,1 %.',
        fuenteEnVoz=True,
        grafico=graf('lineas', 'Desempleo, 2015–2025', DESEMP, 'desempleo.', destacar={'pais': M}, formato=PCT,
                     anotaciones=[(2020, '2020: pandemia', 'Trabajo'), (2025, 'México: 2,7 %', 'Perú,')]),
        visual=foto('File:People sale on Mercado J in Mexico City.jpg', 'Mercado de Jamaica Mexico City', alternativas=['Mexico City market vendors', 'Mercado de Jamaica'],
                    pie='Mercado de Jamaica, Ciudad de México (2017)'),
        disposicion='dividido',
        cifras=[cifra('3,3 % en 2018', 3.28, DESEMP, 'valor', pais=M, anio=2018),
                cifra('2,7 % en 2025', 2.67, DESEMP, 'valor', pais=M, anio=2025),
                cifra('de 3,5 %', 3.49, DESEMP, 'valor', pais=P, anio=2018),
                cifra('a 5,1 %', 5.12, DESEMP, 'valor', pais=P, anio=2025)]),
    esc('dato',
        'Los precios sí subieron más en México. Entre 2019 y 2025, su inflación promedió casi 5 % al año. La de Perú, 3,8 %. Con estos datos no se puede separar cuánto de esa diferencia puso el mínimo.',
        grafico=graf('lineas', 'Inflación, 2019–2025', IPC, 'precios', destacar={'pais': M}, formato=PCT,
                     anotaciones=[(2022, '2022: alimentos y energía', 'promedió')]),
        cifras=[cifra('promedió casi 5 % al año', 4.95, IPC, 'promedio', pais=M),
                cifra('La de Perú, 3,8 %', 3.84, IPC, 'promedio', pais=P)]),
    esc('giro',
        'Aquí aparece una diferencia que pesa más que cualquier decreto. En México, uno de cada cuatro trabajadores trabaja por su cuenta o en un negocio familiar sin sueldo. En Perú, casi la mitad. A ellos el sueldo mínimo no les llega. El vendedor de un mercado, el taxista sin empresa o la costurera que trabaja en su casa no tienen un empleador que les pague el piso legal.',
        grafico=graf('comparacion', '2025: sin sueldo fijo', VULN(2025, 2025), 'diferencia', destacar={'pais': P}, formato=PCT0),
        cifras=[cifra('uno de cada cuatro', 25.3, VULN(2025, 2025), 'valor', pais=M, anio=2025),
                cifra('casi la mitad', 47.5, VULN(2025, 2025), 'valor', pais=P, anio=2025)],
        sellos=[{'texto': 'CASI 1/2', 'pais': P, 'animo': 'triste', 'dice': 'mitad.'}],
        mascota={'pose': 'piensa', 'bocadillo': '¿Y los que no tienen jefe?', 'dice': 'sueldo.'}),
    esc('reenganche',
        'El trabajo aguantó en México, y los precios subieron algo más que en Perú. Falta lo que más le importa a una familia a fin de mes: si dejó de ser pobre.',
        visual=iconos([('👷', 'El empleo aguantó', 'aguantó', 'si'), ('🏷️', 'Precios: algo más altos', 'precios', 'no'), ('🧺', '¿Y la pobreza?', 'pobre.')], titulo='Hasta aquí')),
]}

# ------------------------------------------------------------------ capítulo 3
cap3 = {'titulo': 'Pobreza: el empate de 2018 y lo que vino', 'escenas': [
    esc('planteamiento',
        'Para comparar pobreza entre países hay que usar la misma vara. El Banco Mundial cuenta como pobre a quien vive con menos de 8,30 dólares al día, corregidos por lo que cuestan las cosas en cada país.',
        fuenteEnVoz=True,
        visual=iconos([('🧺', 'Menos de 8,30 al día', 'menos'), ('⚖️', 'Corregido por precios', 'corregidos'), ('🌎', 'La misma vara', 'vara.')], titulo='Quién cuenta como pobre'),
        cifras=[cifra('8,30 dólares al día', 8.3, manual('linea-pobreza-bm', [M], 'Línea de pobreza del Banco Mundial para países de ingreso medio alto', 'US$/día', {M: [[2021, 8.3]]},
                                                           'Banco Mundial: línea de US$ 8,30 al día (PPA 2021), junio de 2025', 'https://www.worldbank.org/en/news/factsheet/2025/06/05/june-2025-global-poverty-update-fact-sheet'), 'valor', pais=M, anio=2021)]),
    esc('dato',
        'En 2018, con esa línea, era pobre el 35 % de los mexicanos y el 35 % de los peruanos. Un empate casi exacto.',
        grafico=graf('comparacion', '2018: pobreza con 8,30 dólares al día', POBR(2018, 2018), '2018,', destacar={'pais': M}, formato=PCT),
        cifras=[cifra('el 35 % de los mexicanos', 35.3, POBR(2018, 2018), 'valor', pais=M, anio=2018),
                cifra('el 35 % de los peruanos', 35.2, POBR(2018, 2018), 'valor', pais=P, anio=2018),
                cifra('Un empate casi exacto', 1.0, POBR(2018, 2018), 'razon', pais=M, paisB=P, anio=2018)],
        rotulo={'texto': '2018: EMPATE', 'dice': 'empate'}),
    esc('dato',
        'Seis años después, las líneas se separan. En 2024, en México, es pobre el 21 %. En Perú, el 36 %. Uno bajó catorce puntos; el otro subió un punto.',
        grafico=graf('lineas', 'Pobreza con 8,30 dólares al día, 2014–2024', POBR(2014, 2024), 'separan.', destacar={'pais': M, 'anio': 2024}, formato=PCT0,
                     anotaciones=[(2018, '2018: empate', 'separan.'), (2020, '2020: pandemia', '2024,')]),
        cifras=[cifra('es pobre el 21 %', 21.4, POBR(2014, 2024), 'valor', pais=M, anio=2024),
                cifra('el 36 %', 36.2, POBR(2014, 2024), 'valor', pais=P, anio=2024),
                cifra('bajó catorce puntos', -13.9, POBR(2014, 2024), 'diferencia', pais=M, anio=2018, anioB=2024),
                cifra('subió un punto', 1.0, POBR(2014, 2024), 'diferencia', pais=P, anio=2018, anioB=2024, tol=0.1)],
        sellos=[{'texto': '21 %', 'pais': M, 'animo': 'feliz', 'dice': '21'}]),
    esc('dato',
        'La distancia entre ricos y pobres también se achica en México. El índice de Gini, donde cero es que todos ganan lo mismo, baja de 46 en 2018 a menos de 43 en 2024. En Perú, de 42 a 40. Los dos bajaron. México bajó unos tres puntos y medio. Perú bajó algo más de dos.',
        grafico=graf('lineas', 'Desigualdad (Gini), 2014–2024', GINI, 'distancia', destacar={'pais': M}, formato={'decimales': 0}),
        visual=foto('File:Puesto en el Mercado de Jamaica. Ciudad de México.jpg', 'Mercado de Jamaica stall Mexico City', alternativas=['Mexico City market stall', 'Mercado de Jamaica Ciudad de Mexico'], pie='Puesto en el Mercado de Jamaica, Ciudad de México (2017)'),
        disposicion='dividido',
        cifras=[cifra('de 46 en 2018', 46.0, GINI, 'valor', pais=M, anio=2018),
                cifra('a menos de 43', 42.6, GINI, 'valor', pais=M, anio=2024),
                cifra('de 42', 42.4, GINI, 'valor', pais=P, anio=2018),
                cifra('a 40', 40.1, GINI, 'valor', pais=P, anio=2024),
                cifra('unos tres puntos y medio', -3.4, GINI, 'diferencia', pais=M, anio=2018, anioB=2024),
                cifra('algo más de dos', -2.3, GINI, 'diferencia', pais=P, anio=2018, anioB=2024)]),
    esc('giro',
        'Antes de darle todo el mérito al mínimo, un matiz. En México cambiaron otras dos cosas. Las remesas que llegan desde Estados Unidos pasaron de menos de 3 % de la economía en 2018 a más de 4 % en 2022. Y desde 2020, la pensión para adultos mayores está en la Constitución.',
        grafico=graf('lineas', 'Remesas recibidas, % de la economía', REMESAS, 'remesas', destacar={'pais': M, 'anio': 2022}, formato=PCT),
        visual=iconos([('💸', 'Más remesas', 'remesas'), ('👵', 'Pensión para mayores', 'pensión')], titulo='Lo otro que cambió'),
        disposicion='dividido',
        cifras=[cifra('menos de 3 %', 2.91, REMESAS, 'valor', pais=M, anio=2018),
                cifra('más de 4 % en 2022', 4.19, REMESAS, 'valor', pais=M, anio=2022)]),
    esc('dato',
        'Los datos no separan cuánto puso cada cosa. En Perú, la pobreza siguió otro camino. Con su propia línea, la del INEI, pasa de 20 % en 2019 a 30 % en 2020, y en 2025 sigue en casi 26 %.',
        grafico=graf('area', 'Perú: pobreza con su línea nacional', POBN, 'datos', destacar={'pais': P, 'anio': 2020}, formato=PCT0),
        visual=foto('File:Mercado Central de Lima 11.jpg', 'Mercado Central Lima', alternativas=['Lima Peru market', 'Mercado Central de Lima'], pie='Mercado Central de Lima (2024)'),
        disposicion='dividido',
        cifras=[cifra('de 20 % en 2019', 20.2, POBN, 'valor', pais=P, anio=2019),
                cifra('a 30 % en 2020', 30.1, POBN, 'valor', pais=P, anio=2020),
                cifra('casi 26 %', 25.7, POBN, 'valor', pais=P, anio=2025)]),
    esc('relato',
        'A eso se sumó un mal año. En 2023, la economía peruana se achicó, entre protestas en el sur y un fenómeno El Niño en la costa norte. Los avances de 2021 y 2022 se frenaron.',
        visual=foto('File:Lima, Peru City -- Skyline (Miraflores).jpg', 'Lima Peru skyline Miraflores', alternativas=['Miraflores Skyline Lima Peru', 'Lima Peru coast skyline'],
                    pie='Lima, Perú (2013)'),
        cifras=[cifra('se achicó', -0.35, wdi('NY.GDP.MKTP.KD.ZG', [P], 'Crecimiento de la economía (% anual)', '%', 2018, 2025), 'valor', pais=P, anio=2023, tol=0.25)],
        rotulo={'texto': 'PERÚ, 2023', 'dice': 'achicó,'}),
    esc('reenganche',
        'México ganó en el bolsillo de los que menos ganan. Pero hay una cuenta que todavía no cierra, y en esa Perú se defiende.'),
]}

# ------------------------------------------------------------------ capítulo 4
cap4 = {'titulo': 'México contra Perú: el marcador del mínimo', 'escenas': [
    esc('planteamiento',
        'Toca el marcador, con datos del Banco Mundial y de los dos gobiernos. Miro cinco cosas: el sueldo mínimo, el empleo, los precios, la pobreza y cuánto crece lo que consume cada persona.',
        fuenteEnVoz=True,
        visual=iconos([('💵', 'Sueldo mínimo', 'mínimo,'), ('👷', 'Empleo', 'empleo,'), ('🏷️', 'Precios', 'precios,'), ('🧺', 'Pobreza', 'pobreza'), ('🛒', 'Consumo', 'consume')], titulo='El marcador')),
    esc('dato',
        'En dólares, el cruce llega en 2023, cuando el mínimo mexicano pasa al peruano. En 2025, son unos 440 dólares al mes contra unos 320. Ojo, el tipo de cambio también empuja: un peso fuerte infla esa cuenta y un peso débil la achica. Por eso la medida que manda es la de antes, la que descuenta la inflación, y esa también la gana México. México gana también el empleo. Su desempleo bajó y el de Perú subió.',
        grafico=graf('lineas', 'Sueldo mínimo al mes en dólares', DOL, 'dólares,', destacar={'pais': M, 'anio': 2023, 'texto': '2023: el cruce'}, formato=USD,
                     anotaciones=[(2024, 'Ojo: tipo de cambio', 'tipo'), (2021, 'Real: gana México', 'inflación,'), (2025, 'Empleo: México', 'empleo.')]),
        cifras=[cifra('el cruce llega en 2023', 1.30, DOL, 'razon', pais=M, paisB=P, anio=2023),
                cifra('unos 440 dólares al mes', 440.6, DOL, 'valor', pais=M, anio=2025),
                cifra('contra unos 320', 316.8, DOL, 'valor', pais=P, anio=2025)],
        ),
    esc('dato',
        'En pobreza, la casilla es de México sin discusión. Con la misma línea del Banco Mundial, en 2024 tiene catorce puntos menos de pobres que en 2018. Perú, en esos seis años, terminó un punto más arriba que donde partió, después del golpe de la pandemia.',
        grafico=graf('lineas', 'Pobreza (US$ 8,30/día): 2018 y 2024', POBR(2018, 2024), 'pobreza,', destacar={'pais': M}, formato=PCT0, anotaciones=[(2018, '2018: empate', 'misma'), (2024, 'México −14 · Perú +1', 'arriba')]),
        cifras=[cifra('catorce puntos menos', -13.9, POBR(2018, 2024), 'diferencia', pais=M, anio=2018, anioB=2024),
                cifra('un punto más arriba', 1.0, POBR(2018, 2024), 'diferencia', pais=P, anio=2018, anioB=2024, tol=0.1)]),
    esc('relato',
        'Perú también se movió. Desde el 1 de octubre de 2026, su mínimo es de 1.230 soles, y el decreto promete otros 70 para llegar a 1.300. México ya fijó el suyo para enero: 348 pesos al día, un 10,5 % más, su alza más chica desde 2019.',
        visual=iconos([('🇵🇪', 'Perú: S/ 1.230 desde octubre', 'octubre'), ('➕', 'Promesa: S/ 1.300', '1.300.'), ('🇲🇽', 'México 2027: +10,5 %', 'enero:')], titulo='Lo más reciente'),
        cifras=[cifra('1.230 soles', 1230, PEMIN, 'valor', pais=P, anio=2026),
                cifra('otros 70', 70, manual('rmv-peru-tramos', [P], 'Remuneración mínima vital: tramos del DS 015-2026-TR (soles)', 'soles', {P: [[2026, 100], [2027, 70]]},
                                              'MTPE: DS 015-2026-TR, alza de S/ 170 en dos tramos', URL_MTPE), 'valor', pais=P, anio=2027),
                cifra('348 pesos al día', 348.12, MXMIN, 'valor', pais=M, anio=2027),
                cifra('un 10,5 % más', 10.5, MXMIN, 'variacion', pais=M, anio=2026, anioB=2027)]),
    esc('giro',
        'Ahora, las casillas que gana Perú. Aparte de los precios más quietos, el consumo de los hogares por persona, medido en dólares de 2015, creció algo más: 6 % entre 2018 y 2025, contra 5 % en México. Y el trabajo sin sueldo fijo bajó de 53 % a menos de 48 %.',
        grafico=graf('lineas', 'Consumo por persona (2018 = 100)', CONSI, 'casillas', destacar={'pais': P, 'anio': 2025}, formato={'decimales': 0}, anotaciones=[(2025, 'Perú 106 · México 105', '6')]),
        cifras=[cifra('6 % entre 2018 y 2025', 6.26, CONS, 'variacion', pais=P, anio=2018, anioB=2025, tol=0.1), cifra('creció algo más', 106.3, CONSI, 'valor', pais=P, anio=2025),
                cifra('contra 5 % en México', 5.45, CONS, 'variacion', pais=M, anio=2018, anioB=2025, tol=0.1),
                cifra('de 53 %', 52.9, VULN(2018, 2025), 'valor', pais=P, anio=2018),
                cifra('a menos de 48 %', 47.5, VULN(2018, 2025), 'valor', pais=P, anio=2025)],
        rotulo={'texto': 'PUNTOS PARA PERÚ', 'dice': 'Perú.'}),
    esc('significado',
        'Lo que me llevo, para alguien en Lima o en Ciudad de México. Subir el mínimo con fuerza no le costó a México el empleo que se temía, y coincidió con una baja de pobreza que Perú no tuvo. En la cuenta, México se lleva tres casillas y Perú dos. '
        'Pero en Perú casi la mitad de los que trabajan no cobra un sueldo, y para ellos el decreto es una noticia, no un aumento. '
        'El mínimo le sirve a quien tiene sueldo. Lo que muestran estos datos es que México tenía a más gente con sueldo para cobrarlo. Perú tuvo precios más quietos, pero su mínimo igual perdió frente a ellos. El reto peruano no es solo cuánto dice el decreto, sino cuántos llegan a cobrarlo.',
        visual=mapa([M, P], zoom=1.6, centro=CENTRO2, etiquetas=[CDMX, LIMA], viaje={'desde': M, 'hasta': P, 'dice': 'Perú'}),
        rotulo={'texto': 'QUIÉN TIENE SUELDO', 'dice': 'sueldo.'}),
    esc('reenganche', 'Queda un número.'),
]}

numero = {
    'texto': ('Es casi cero. Eso cambió lo que produce cada mexicano entre 2018 y 2025, corregido por precios: un 0,4 % menos, según el Banco Mundial. '
              'El mínimo real se multiplicó por más de dos en una economía que por persona no creció. El de Perú rindió menos que en 2018, y lo que produce cada peruano subió un 4,5 %. Por eso la pregunta que dejan abierta los datos no es si México puede subir el mínimo, sino por cuánto tiempo puede hacerlo sin que crezca lo que produce cada persona.'),
    'grafico': graf('lineas', 'Producción por persona, 2014–2025', PPA, 'cero.', destacar={'pais': M}, formato=USD,
                    anotaciones=[(2018, '2018', 'mexicano'), (2025, 'México: −0,4 %', 'menos,'), (2024, 'Perú: +4,5 %', '4,5'), (2022, 'México: mínimo ×2,25', 'multiplicó'), (2021, '¿Hasta cuándo?', 'tiempo')]),
    'cifras': [cifra('un 0,4 % menos', -0.39, PPA, 'variacion', pais=M, anio=2018, anioB=2025, tol=0.15),
               cifra('por más de dos', 225.1, REAL, 'valor', pais=M, anio=2025),
               cifra('subió un 4,5 %', 4.52, PPA, 'variacion', pais=P, anio=2018, anioB=2025)],
}

props = {
    'id': ID,
    'cabecera': 'MÉXICO Y PERÚ · SUELDO MÍNIMO',
    'gancho': gancho,
    'promesa': promesa,
    'promesaVisual': promesaVisual,
    'indice': ['Dos ritmos', '¿Y el empleo?', 'La pobreza', 'El marcador'],
    'estructura': 'cuanto-rinde',
    'capitulos': [cap1, cap2, cap3, cap4],
    'numeroQueNadieMira': numero,
    'remate': 'México subió el sueldo de los que menos ganan. Perú subió lo que produce cada persona.',
    'siguiente': 'Perú dejó sacar la plata de las AFP varias veces desde 2020. ¿Qué les quedó para jubilarse a los que la sacaron?',
    'miniatura': {'texto': '¿QUIÉN GANÓ?'},
    'fuentes': [
        {'texto': 'CONASAMI: salario mínimo general 2027 (comunicado del 7-XII-2026) y resoluciones anuales en el DOF', 'url': URL_CONASAMI},
        {'texto': 'DOF: resolución de la CONASAMI, salarios mínimos vigentes desde el 1-I-2026', 'url': 'https://dof.gob.mx/nota_detalle_popup.php?codigo=5775534'},
        {'texto': 'MTPE: Decreto Supremo 015-2026-TR (RMV de S/ 1.130 a S/ 1.300 en dos tramos)', 'url': URL_MTPE},
        {'texto': 'MTPE: Gobierno aumentó el sueldo mínimo a S/ 1.025 (DS 003-2022-TR)', 'url': 'https://www.gob.pe/institucion/mtpe/noticias/597306-gobierno-aumento-el-sueldo-minimo-a-s-1-025'},
        {'texto': 'Banco Mundial, WDI: tipo de cambio (PA.NUS.FCRF) e IPC (FP.CPI.TOTL, FP.CPI.TOTL.ZG), CC BY 4.0', 'url': 'https://data.worldbank.org/indicator/PA.NUS.FCRF'},
        {'texto': 'Banco Mundial, WDI: desempleo (SL.UEM.TOTL.ZS) y empleo vulnerable (SL.EMP.VULN.ZS), estimaciones de la OIT, CC BY 4.0', 'url': 'https://data.worldbank.org/indicator/SL.EMP.VULN.ZS'},
        {'texto': 'Banco Mundial, WDI: pobreza (SI.POV.UMIC, SI.POV.NAHC), Gini (SI.POV.GINI), remesas (BX.TRF.PWKR.DT.GD.ZS), CC BY 4.0', 'url': 'https://data.worldbank.org/indicator/SI.POV.UMIC'},
        {'texto': 'Banco Mundial, WDI: producción por persona (NY.GDP.PCAP.PP.KD), consumo por persona (NE.CON.PRVT.PC.KD), población (SP.POP.TOTL), CC BY 4.0', 'url': 'https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.KD'},
    ],
}

descripcion = '''¿A quién le fue mejor: a México, que desde 2019 subió su sueldo mínimo cada año, o a Perú, que lo dejó cuatro años en 930 soles? Antes, Ecuador contra Perú: https://youtu.be/hRv0THGMPk4

Del anuncio en el Palacio Nacional, el 17 de diciembre de 2018, al alza peruana a 1.230 soles del 1 de octubre de 2026. Con los montos oficiales de cada gobierno y la misma vara del Banco Mundial para los dos: en 2018, el mínimo peruano valía el doble en dólares que el mexicano; en 2023 se cruzaron.
Descontada la inflación, en 2025 el mínimo mexicano rendía más del doble que en 2018; el peruano, que subió dos veces en soles (de 930 a 1.130), rendía un poco menos que en 2018. En 2018 los dos países tenían la misma pobreza con la línea de 8,30 dólares al día; en 2024, México 21 % y Perú 36 %. Perú gana en precios, en consumo por persona y en producción.

Fuentes:
- CONASAMI (gob.mx) y DOF: salario mínimo general 2018–2027.
- MTPE (gob.pe): remuneración mínima vital, DS 004-2018-TR, 003-2022-TR, 006-2024-TR y 015-2026-TR.
- Banco Mundial, WDI (CC BY 4.0): PA.NUS.FCRF, FP.CPI.TOTL, FP.CPI.TOTL.ZG, SL.UEM.TOTL.ZS, SL.EMP.VULN.ZS, SI.POV.UMIC, SI.POV.NAHC, SI.POV.GINI, BX.TRF.PWKR.DT.GD.ZS, NE.CON.PRVT.PC.KD, NY.GDP.PCAP.PP.KD, SP.POP.TOTL https://data.worldbank.org
- Sueldo mínimo en dólares y en poder de compra: cálculo propio con esos datos (México: monto diario × 30,4 días).

Voz sintetizada. Guion, gráficos y montaje propios a partir de datos abiertos; fotos de Wikimedia Commons con su crédito abajo.
No es asesoría financiera: el video describe lo que muestran los datos.'''

guion = {'plantilla': 'tesis', 'id': ID, 'titulo': 'México duplicó su sueldo mínimo y Perú no. ¿Quién ganó?', 'descripcion': descripcion,
         'hashtags': ['#peru', '#mexico', '#economia', '#sueldominimo', '#datos'], 'props': props}

# ---- chequeo local: cada `dice` es palabra literal de su texto
def tokens(t): return t.split()
def chk(texto, d, donde):
    if d and d not in tokens(texto): print(f'DICE NO LITERAL [{donde}]: {d!r}', file=sys.stderr)
for v in gancho['visuales']: chk(gancho['texto'], v.get('dice'), 'gancho')
for cf in gancho['cifras']:
    if cf['texto'] not in gancho['texto']: print('CIFRA NO LITERAL gancho', cf['texto'], file=sys.stderr)
for ci, c in enumerate(props['capitulos']):
    for k, e in enumerate(c['escenas']):
        t = e['texto']; w = f'c{ci}e{k}'
        if 'grafico' in e:
            chk(t, e['grafico'].get('dice'), w + ' graf')
            for a in e['grafico'].get('anotaciones', []): chk(t, a.get('dice'), w + ' anot')
        if 'visual' in e:
            v = e['visual']; chk(t, v.get('dice'), w + ' vis')
            for it in v.get('items', []): chk(t, it.get('dice'), w + ' item')
            if v.get('viaje'): chk(t, v['viaje'].get('dice'), w + ' viaje')
        for s in e.get('sellos', []): chk(t, s['dice'], w + ' sello')
        if 'rotulo' in e: chk(t, e['rotulo'].get('dice'), w + ' rot')
        if 'mascota' in e: chk(t, e['mascota'].get('dice'), w + ' masc')
        for cf in e.get('cifras', []):
            if cf['texto'] not in t: print(f'CIFRA NO LITERAL [{w}]: {cf["texto"]!r}', file=sys.stderr)
for a in numero['grafico'].get('anotaciones', []): chk(numero['texto'], a.get('dice'), 'num')
chk(numero['texto'], numero['grafico']['dice'], 'num graf')
for cf in numero['cifras']:
    if cf['texto'] not in numero['texto']: print('CIFRA NO LITERAL num', cf['texto'], file=sys.stderr)
lineas = [gancho['texto'], promesa] + [e['texto'] for c in props['capitulos'] for e in c['escenas']] + [numero['texto'], props['remate'], props['siguiente']]
n = sum(len([x for x in l.split() if re.search(r'\w', x)]) for l in lineas)
print(f'palabras: {n}', file=sys.stderr)
print(json.dumps(guion, ensure_ascii=False, indent=1))

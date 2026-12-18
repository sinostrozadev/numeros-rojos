#!/usr/bin/env python3
"""Shorts `grafico` de las ranuras jue 24, vie 25 y sáb 26 de diciembre de 2026 (13:00).
   python3 -I contenido/fuentes-guion/shorts-2026-12-24-26.py  → escribe los tres en contenido/guiones/"""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SALIDA = os.path.join(RAIZ, 'contenido', 'guiones')
PIE = ('Voz sintetizada. Gráficos generados a partir de datos abiertos.\n'
       'No es asesoría financiera: el video describe lo que muestran los datos.')


def wdi(ind, paises, desde, hasta, etiqueta, unidad):
    return {'fuente': 'wdi', 'indicador': ind, 'paises': paises, 'desde': desde, 'hasta': hasta,
            'etiqueta': etiqueta, 'unidad': unidad}


def cifra(texto, valor, datos, op, pais=None, paisB=None, anio=None, anioB=None, tol=None):
    c = {'datos': datos, 'operacion': op}
    for k, v in (('pais', pais), ('paisB', paisB), ('anio', anio), ('anioB', anioB)):
        if v is not None:
            c[k] = v
    out = {'texto': texto, 'valor': valor, 'calculo': c}
    if tol is not None:
        out['tolerancia'] = tol
    return out


def guardar(slug, titulo, descripcion, hashtags, props):
    gid = f'pendiente-grafico-{slug}'
    props = {'id': gid, **props}
    g = {'plantilla': 'grafico', 'id': gid, 'titulo': titulo, 'descripcion': descripcion,
         'hashtags': hashtags, 'props': props}
    ruta = os.path.join(SALIDA, f'2026-12-18-grafico-{slug}.json')
    with open(ruta, 'w', encoding='utf-8') as f:
        json.dump(g, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(ruta, len(titulo))


# ───────────────────────────── jue 24: Argentina–Perú, el cepo al dólar
PIB_AP = wdi('NY.GDP.PCAP.KD', ['PER', 'ARG'], 2011, 2025, 'PIB por persona (US$ de 2015)', 'US$ de 2015')
TC_ARG = wdi('PA.NUS.FCRF', ['ARG'], 2011, 2025, 'Pesos argentinos por dólar (oficial, promedio anual)', '$ por US$')
TC_PER = wdi('PA.NUS.FCRF', ['PER'], 2011, 2025, 'Soles por dólar (promedio anual)', 'S/ por US$')

guardar(
    'argentina-peru-cepo',
    'Argentina le puso cepo al dólar y Perú no. ¿Quién ganó?',
    '¿Sirve cerrar el dólar para cuidar la economía? Argentina lo hizo; Perú dejó que se comprara y vendiera libremente.\n\n'
    'En octubre de 2011 la AFIP empezó a controlar cada compra de dólares (Resolución General 3210). Esas restricciones se '
    'levantaron en diciembre de 2015 y volvieron el 1 de septiembre de 2019 (Decreto 609/2019); desde el 14 de abril de 2025 '
    'las personas pueden comprar dólares sin autorización previa del BCRA (BCRA, Comunicación «A» 8226). Perú no restringió la compra de dólares: su '
    'Constitución de 1993 garantiza en el artículo 64 la libre tenencia y disposición de moneda extranjera.\n'
    'Entre 2011 y 2025, según el Banco Mundial, el dólar oficial pasó de unos 4 a más de 1.200 pesos en promedio anual, y de '
    'unos 2,75 a unos 3,57 soles. En el mismo lapso, el PIB por persona en dólares de 2015 bajó 5 % en Argentina y subió 26 % en '
    'Perú. Aun así, un argentino todavía produce casi el doble que un peruano.\n'
    'Los datos muestran cómo le fue a cada uno; no prueban que el cepo sea la única causa: en esos años pesaron también la '
    'inflación, la deuda, los precios de los metales y la pandemia.\n'
    'Otra comparación del canal con Perú: «Ecuador adoptó el dólar y Perú no. ¿Quién ganó?».\n\n'
    'Fuentes:\n'
    '- Banco Mundial, WDI: PIB por persona en US$ de 2015 (NY.GDP.PCAP.KD), CC BY 4.0 https://data.worldbank.org/indicator/NY.GDP.PCAP.KD?locations=AR-PE\n'
    '- Banco Mundial, WDI: tipo de cambio oficial (PA.NUS.FCRF), CC BY 4.0 https://data.worldbank.org/indicator/PA.NUS.FCRF?locations=AR-PE\n'
    '- AFIP, Resolución General 3210/2011 (Boletín Oficial, 31-10-2011) https://www.argentina.gob.ar/normativa/nacional/norma-188904\n'
    '- Decreto 609/2019, Boletín Oficial de la República Argentina https://www.argentina.gob.ar/normativa/nacional/decreto-609-2019-327566/texto\n'
    '- BCRA, Comunicación «A» 8226 (11-04-2025), Boletín Oficial https://www.boletinoficial.gob.ar/detalleAviso/primera/324125/20250416\n'
    '- Constitución Política del Perú, artículo 64 (Congreso de la República) https://www.congreso.gob.pe/Docs/files/constitucion1993.pdf\n\n'
    + PIE,
    ['#shorts', '#economia', '#argentina', '#peru', '#dolar', '#cepo'],
    {
        'gancho': {
            'texto': 'Argentina le puso cepo al dólar en 2011. Desde entonces, lo que produce un argentino bajó 5 %. Un peruano, subió 26 %.',
            'rotulo': 'PERÚ +26 % · ARGENTINA −5 %',
            'cifras': [
                cifra('bajó 5 %', -5.4, PIB_AP, 'variacion', 'ARG', anio=2011, anioB=2025, tol=0.1),
                cifra('subió 26 %', 26.4, PIB_AP, 'variacion', 'PER', anio=2011, anioB=2025),
            ],
        },
        'grafico': {
            'tipo': 'lineas', 'titulo': 'Lo que produce cada persona, 2011–2025', 'datos': PIB_AP,
            'destacar': {'pais': 'PER', 'anio': 2025},
            'anotaciones': [{'anio': 2011, 'texto': 'Cepo'}, {'anio': 2015, 'texto': 'Se levanta'},
                            {'anio': 2019, 'texto': 'Vuelve'}, {'anio': 2025, 'texto': 'Se libera'}],
            'formato': {'prefijo': 'US$ ', 'decimales': 0},
        },
        'escenas': [
            {
                'tipo': 'dato',
                'texto': 'En 2011 Argentina limitó la compra de dólares. Un dólar oficial costaba 4 pesos. '
                         'En 2025, más de mil doscientos, dice el Banco Mundial.',
                'fuenteEnVoz': True,
                'grafico': {'tipo': 'lineas', 'titulo': 'Pesos por dólar (oficial)', 'datos': TC_ARG,
                            'destacar': {'pais': 'ARG', 'anio': 2025},
                            'anotaciones': [{'anio': 2019, 'texto': 'Cepo otra vez'}],
                            'formato': {'prefijo': '$ ', 'decimales': 0}, 'dice': 'dólar'},
                'cifras': [
                    cifra('costaba 4 pesos', 4.11, TC_ARG, 'valor', 'ARG', anio=2011),
                    cifra('más de mil doscientos', 1241, TC_ARG, 'valor', 'ARG', anio=2025),
                ],
                'rotulo': {'texto': 'DE 4 A 1.241 PESOS', 'dice': 'doscientos,'},
                'sellos': [{'texto': '×300', 'pais': 'ARG', 'animo': 'triste', 'dice': 'doscientos,'}],
            },
            {
                'tipo': 'dato',
                'texto': 'Perú dejó el dólar libre: su Constitución lo garantiza. Ahí pasó de dos soles setenta y cinco a tres cincuenta y siete.',
                'grafico': {'tipo': 'contador', 'titulo': 'Soles por dólar en 2025', 'datos': TC_PER,
                            'destacar': {'pais': 'PER', 'anio': 2025, 'texto': 'Soles por dólar · 2025'},
                            'formato': {'prefijo': 'S/ ', 'decimales': 2}, 'dice': 'Perú'},
                'cifras': [
                    cifra('dos soles setenta y cinco', 2.75, TC_PER, 'valor', 'PER', anio=2011),
                    cifra('tres cincuenta y siete', 3.57, TC_PER, 'valor', 'PER', anio=2025),
                ],
                'rotulo': {'texto': 'S/ 2,75 → S/ 3,57', 'dice': 'siete.'},
            },
            {
                'tipo': 'giro',
                'texto': 'Pero la ventaja sigue del otro lado: un argentino todavía produce casi el doble que un peruano.',
                'grafico': {'tipo': 'lineas', 'titulo': 'La distancia se achica, pero sigue', 'datos': PIB_AP,
                            'destacar': {'pais': 'ARG', 'anio': 2025},
                            'formato': {'prefijo': 'US$ ', 'decimales': 0}, 'dice': 'argentino'},
                'cifras': [cifra('casi el doble', 1.93, PIB_AP, 'razon', 'ARG', 'PER', 2025)],
                'rotulo': {'texto': 'ARGENTINA ×1,9', 'dice': 'doble'},
                'enfasis': {'pais': 'ARG'},
            },
        ],
        'remate': 'Los datos no prueban que el cepo sea la causa. ¿En tu país puedes comprar dólares sin límite?',
        'fuentes': [
            {'texto': 'Banco Mundial, WDI: PIB por persona en US$ de 2015 (NY.GDP.PCAP.KD), CC BY 4.0',
             'url': 'https://data.worldbank.org/indicator/NY.GDP.PCAP.KD?locations=AR-PE'},
            {'texto': 'Banco Mundial, WDI: tipo de cambio oficial (PA.NUS.FCRF), CC BY 4.0',
             'url': 'https://data.worldbank.org/indicator/PA.NUS.FCRF?locations=AR-PE'},
            {'texto': 'BCRA, Comunicación «A» 8226 (11-04-2025): compra de dólares de personas humanas sin conformidad previa',
             'url': 'https://www.boletinoficial.gob.ar/detalleAviso/primera/324125/20250416'},
            {'texto': 'Constitución Política del Perú, artículo 64: libre tenencia y disposición de moneda extranjera',
             'url': 'https://www.congreso.gob.pe/Docs/files/constitucion1993.pdf'},
        ],
    },
)

# ───────────────────────────── vie 25: Paraguay–Perú, impuesto a las empresas
TASA = {'fuente': 'manual', 'indicador': 'tasa-impuesto-empresas-2025', 'paises': ['PER', 'PRY'],
        'etiqueta': 'Impuesto a la renta de las empresas, tasa general 2025 (%)', 'unidad': '%',
        'valores': {'PER': [[2025, 29.5]], 'PRY': [[2025, 10]]},
        'fuenteTexto': 'SUNAT (D. Leg. 1261: 29,5 %) y DNIT Paraguay (Ley 6380/19, IRE: 10 %)',
        'fuenteUrl': 'https://www.dnit.gov.py/web/portal-institucional/w/d-ley-n-6380-19'}
IED = wdi('BX.KLT.DINV.WD.GD.ZS', ['PER', 'PRY'], 2006, 2025, 'Inversión extranjera directa (% del PIB)', '% del PIB')
PIB_PP = wdi('NY.GDP.PCAP.KD', ['PER', 'PRY'], 2006, 2025, 'PIB por persona (US$ de 2015)', 'US$ de 2015')

guardar(
    'paraguay-peru-impuestos',
    'Paraguay cobra 10 % a empresas; Perú, 29,5 %. ¿Quién ganó?',
    '¿Un impuesto bajo a las empresas hace crecer más a un país? Paraguay lo tiene en 10 %; Perú, en 29,5 %.\n\n'
    'Desde 2006 la tasa general del impuesto a la renta de las empresas en Paraguay es de 10 % (Ley 2421/04; el IRACIS fue '
    'reemplazado por el IRE, también de 10 %, con la Ley 6380/19). En Perú la tasa general era de 30 % hasta 2014, de 28 % en '
    '2015 y 2016, y es de 29,5 % desde 2017 (Decreto Legislativo 1261). Perú tiene además un régimen para pequeñas empresas que '
    'cobra 10 % sobre las primeras 15 UIT de renta.\n'
    'Entre 2006 y 2025, según el Banco Mundial, la inversión extranjera directa que llegó a Perú fue en promedio 3,8 % de su '
    'economía al año; a Paraguay, 1,8 %. En el mismo lapso, el PIB por persona en dólares de 2015 subió 68 % en Perú y 62 % en '
    'Paraguay: en 2006 un paraguayo producía 6 % más que un peruano (4.349 contra 4.091 US$ de 2015) y hoy los dos producen casi lo mismo por persona.\n'
    'Los datos muestran cómo le fue a cada uno; no prueban que los impuestos sean la causa: en Perú pesó mucho la minería, y '
    'en Paraguay, la soja, la carne y la electricidad de sus represas.\n'
    'Otra comparación del canal con Perú: «México se ató a EE. UU. y Perú no. ¿Quién ganó?».\n\n'
    'Fuentes:\n'
    '- Banco Mundial, WDI: inversión extranjera directa, entradas netas (% del PIB) (BX.KLT.DINV.WD.GD.ZS), CC BY 4.0 https://data.worldbank.org/indicator/BX.KLT.DINV.WD.GD.ZS?locations=PE-PY\n'
    '- Banco Mundial, WDI: PIB por persona en US$ de 2015 (NY.GDP.PCAP.KD), CC BY 4.0 https://data.worldbank.org/indicator/NY.GDP.PCAP.KD?locations=PE-PY\n'
    '- DNIT Paraguay, Ley 6380/19 (IRE, 10 %) https://www.dnit.gov.py/web/portal-institucional/w/d-ley-n-6380-19\n'
    '- DNIT Paraguay, Ley 2421/04 https://www.dnit.gov.py/web/portal-institucional/w/k-ley-n-2-421-04\n'
    '- SUNAT, tasas del impuesto a la renta de empresas https://renta.sunat.gob.pe/empresas/tasas-de-impuesto\n'
    '- El Peruano, Decreto Legislativo 1261 (29,5 % desde 2017) https://elperuano.pe/noticia/49191-aumentaran-ir-de-28-a-295-para-gran-empresa\n\n'
    + PIE,
    ['#shorts', '#economia', '#paraguay', '#peru', '#impuestos'],
    {
        'gancho': {
            'texto': 'Paraguay cobra a sus empresas un impuesto de 10 %. Perú, casi el triple.',
            'rotulo': '10 % VS 29,5 %',
            'cifras': [
                cifra('un impuesto de 10 %', 10, TASA, 'valor', 'PRY', anio=2025),
                cifra('casi el triple', 2.95, TASA, 'razon', 'PER', 'PRY', 2025),
            ],
        },
        'grafico': {
            'tipo': 'barras', 'titulo': 'Impuesto a las empresas, tasa general', 'datos': TASA,
            'destacar': {'pais': 'PRY'}, 'formato': {'sufijo': ' %', 'decimales': 1},
        },
        'escenas': [
            {
                'tipo': 'dato',
                'texto': 'Con impuestos bajos se espera más inversión de afuera. Pero desde 2006, según el Banco Mundial, '
                         'a Perú llegó más: casi 4 % de su economía al año, mucha para la minería. A Paraguay, menos de 2 %.',
                'fuenteEnVoz': True,
                'grafico': {'tipo': 'lineas', 'titulo': 'Inversión que llega de afuera (% de la economía)', 'datos': IED,
                            'destacar': {'pais': 'PER'}, 'formato': {'sufijo': ' %', 'decimales': 1}, 'dice': 'Pero'},
                'cifras': [
                    cifra('casi 4 %', 3.8, IED, 'promedio', 'PER'),
                    cifra('menos de 2 %', 1.8, IED, 'promedio', 'PRY'),
                ],
                'rotulo': {'texto': 'PERÚ 3,8 % · PARAGUAY 1,8 %', 'dice': 'Paraguay,'},
                'sellos': [{'texto': '×2', 'pais': 'PER', 'dice': 'Paraguay,'}],
            },
            {
                'tipo': 'giro',
                'texto': 'Y aun así, lo que produce cada persona creció parecido: 68 % en Perú, 62 % en Paraguay.',
                'grafico': {'tipo': 'lineas', 'titulo': 'Lo que produce cada persona, 2006–2025', 'datos': PIB_PP,
                            'destacar': {'pais': 'PER', 'anio': 2025},
                            'formato': {'prefijo': 'US$ ', 'decimales': 0}, 'dice': 'produce'},
                'cifras': [
                    cifra('68 % en Perú', 68.4, PIB_PP, 'variacion', 'PER', anio=2006, anioB=2025),
                    cifra('62 % en Paraguay', 61.6, PIB_PP, 'variacion', 'PRY', anio=2006, anioB=2025),
                ],
                'rotulo': {'texto': '+68 % · +62 %', 'dice': 'Paraguay.'},
                'sellos': [{'texto': '+68 / +62', 'pais': 'PER', 'dice': 'Paraguay.'}],
                'enfasis': {'pais': 'PER'},
            },
            {
                'tipo': 'dato',
                'texto': 'En 2006 un paraguayo producía algo más que un peruano. Hoy, prácticamente lo mismo.',
                'grafico': {'tipo': 'comparacion', 'titulo': 'Lo que producía cada persona, 2006', 'datos': PIB_PP,
                            'destacar': {'pais': 'PRY', 'anio': 2006},
                            'formato': {'prefijo': 'US$ ', 'decimales': 0}, 'dice': 'En'},
                'cifras': [cifra('algo más que un peruano', 1.06, PIB_PP, 'razon', 'PRY', 'PER', 2006),
                           cifra('prácticamente lo mismo', 1.0, PIB_PP, 'razon', 'PRY', 'PER', 2025)],
                'rotulo': {'texto': 'HOY, EMPATE', 'dice': 'mismo.'},
            },
        ],
        'remate': 'Impuesto bajo o alto, hoy empatan. Dos países no prueban qué causa qué. ¿Qué pesa más?',
        'fuentes': [
            {'texto': 'Banco Mundial, WDI: inversión extranjera directa, entradas netas (% del PIB), CC BY 4.0',
             'url': 'https://data.worldbank.org/indicator/BX.KLT.DINV.WD.GD.ZS?locations=PE-PY'},
            {'texto': 'Banco Mundial, WDI: PIB por persona en US$ de 2015 (NY.GDP.PCAP.KD), CC BY 4.0',
             'url': 'https://data.worldbank.org/indicator/NY.GDP.PCAP.KD?locations=PE-PY'},
            {'texto': 'DNIT Paraguay, Ley 6380/19: impuesto a la renta empresarial (IRE), 10 %',
             'url': 'https://www.dnit.gov.py/web/portal-institucional/w/d-ley-n-6380-19'},
            {'texto': 'SUNAT, tasas del impuesto a la renta de tercera categoría (29,5 % desde 2017)',
             'url': 'https://renta.sunat.gob.pe/empresas/tasas-de-impuesto'},
        ],
    },
)

# ───────────────────────────── sáb 26: Costa Rica–Perú, sin ejército
PIB_CP = wdi('NY.GDP.PCAP.KD', ['PER', 'CRI'], 1960, 2025, 'PIB por persona (US$ de 2015)', 'US$ de 2015')
VIDA = wdi('SP.DYN.LE00.IN', ['PER', 'CRI'], 1960, 2024, 'Esperanza de vida al nacer (años)', 'años')

guardar(
    'costa-rica-peru-ejercito',
    'Costa Rica abolió su ejército y Perú no. ¿Quién ganó?',
    '¿A quién le fue mejor desde 1960: a Costa Rica, sin ejército, o a Perú? Costa Rica lo abolió en 1948; Perú mantuvo sus Fuerzas Armadas.\n\n'
    'El 1 de diciembre de 1948 la Junta Fundadora de la Segunda República abolió el ejército de Costa Rica, y el artículo 12 '
    'de la Constitución de 1949 lo proscribe como institución permanente (deja solo fuerzas de policía). Perú mantiene Ejército, '
    'Marina y Fuerza Aérea.\n'
    'Según el Banco Mundial, en 1960 un costarricense producía un tercio más que un peruano (PIB por persona en dólares de 2015); '
    'en 2025, más del doble. En esperanza de vida, la distancia se achicó: 13 años en 1960, 3 años en 2024.\n'
    'Los datos muestran cómo le fue a cada uno; no prueban que el ejército sea la causa. Costa Rica ya iba adelante en 1960, y '
    'en el camino pesaron muchas otras cosas: guerras internas, crisis, minería, turismo, educación y salud pública.\n'
    'Otra comparación del canal: «Costa Rica era más pobre que México. ¿Qué pasó?».\n\n'
    'Fuentes:\n'
    '- Banco Mundial, WDI: PIB por persona en US$ de 2015 (NY.GDP.PCAP.KD), CC BY 4.0 https://data.worldbank.org/indicator/NY.GDP.PCAP.KD?locations=CR-PE\n'
    '- Banco Mundial, WDI: esperanza de vida al nacer (SP.DYN.LE00.IN), CC BY 4.0 https://data.worldbank.org/indicator/SP.DYN.LE00.IN?locations=CR-PE\n'
    '- UNESCO, Memoria del Mundo: abolición del ejército en Costa Rica https://en.unesco.org/memoryoftheworld/registry/209\n'
    '- Asamblea Legislativa de Costa Rica, expediente 24.297 (abolición del 1-12-1948 y artículo 12) https://salaconstitucional.poder-judicial.go.cr/images/Proyectos_de_Ley/Texto_Base_24297.pdf\n\n'
    + PIE,
    ['#shorts', '#economia', '#costarica', '#peru', '#historia'],
    {
        'gancho': {
            'texto': 'Costa Rica eliminó su ejército en 1948. Perú no. Hoy un costarricense produce más del doble, en dólares.',
            'rotulo': 'COSTA RICA ×2,3',
            'cifras': [cifra('más del doble', 2.27, PIB_CP, 'razon', 'CRI', 'PER', 2025)],
        },
        'grafico': {
            'tipo': 'lineas', 'titulo': 'Lo que produce cada persona, 1960–2025', 'datos': PIB_CP,
            'destacar': {'pais': 'CRI', 'anio': 2025},
            'formato': {'prefijo': 'US$ ', 'decimales': 0},
        },
        'escenas': [
            {
                'tipo': 'dato',
                'texto': 'Ojo: ya partía adelante. En 1960, dice el Banco Mundial, producía un tercio más que un peruano.',
                'fuenteEnVoz': True,
                'grafico': {'tipo': 'lineas', 'titulo': 'En 1960 ya iba adelante', 'datos': PIB_CP,
                            'destacar': {'pais': 'CRI', 'anio': 1960},
                            'formato': {'prefijo': 'US$ ', 'decimales': 0}, 'dice': '1960,'},
                'cifras': [cifra('un tercio más', 1.33, PIB_CP, 'razon', 'CRI', 'PER', 1960)],
                'rotulo': {'texto': '1960: +33 %', 'dice': 'tercio'},
            },
            {
                'tipo': 'giro',
                'texto': 'Pero en esperanza de vida, Perú casi lo alcanza. En 1960 la de Costa Rica era 13 años más alta. En 2024, solo 3.',
                'grafico': {'tipo': 'lineas', 'titulo': 'Esperanza de vida al nacer', 'datos': VIDA,
                            'destacar': {'pais': 'PER', 'anio': 2024},
                            'formato': {'sufijo': ' años', 'decimales': 0}, 'dice': 'esperanza'},
                'cifras': [
                    cifra('13 años más alta', 12.9, VIDA, 'diferencia', 'CRI', 'PER', 1960),
                    cifra('En 2024, solo 3', 3.1, VIDA, 'diferencia', 'CRI', 'PER', 2024, tol=0.1),
                ],
                'rotulo': {'texto': 'DE 13 AÑOS A 3', 'dice': '3.'},
                'sellos': [{'texto': '13 → 3', 'pais': 'PER', 'dice': '3.'}],
                'enfasis': {'pais': 'PER'},
            },
            {
                'tipo': 'dato',
                'texto': 'Desde 1960, la esperanza de vida subió veintisiete años en Perú y diecisiete en Costa Rica.',
                'grafico': {'tipo': 'lineas', 'titulo': 'Esperanza de vida, 1960–2024', 'datos': VIDA,
                            'destacar': {'pais': 'PER', 'anio': 2024},
                            'anotaciones': [{'anio': 1960, 'texto': '50,6 y 63,5', 'dice': '1960,'}],
                            'formato': {'sufijo': ' años', 'decimales': 1}, 'dice': 'subió'},
                'cifras': [
                    cifra('veintisiete años en Perú', 27.3, VIDA, 'diferencia', 'PER', anio=1960, anioB=2024),
                    cifra('diecisiete en Costa Rica', 17.5, VIDA, 'diferencia', 'CRI', anio=1960, anioB=2024),
                ],
                'rotulo': {'texto': '+27 AÑOS · +17 AÑOS', 'dice': 'Rica.'},
            },
        ],
        'remate': 'Los datos no prueban que fuera por el ejército. ¿Qué crees que hizo la diferencia?',
        'fuentes': [
            {'texto': 'Banco Mundial, WDI: PIB por persona en US$ de 2015 (NY.GDP.PCAP.KD), CC BY 4.0',
             'url': 'https://data.worldbank.org/indicator/NY.GDP.PCAP.KD?locations=CR-PE'},
            {'texto': 'Banco Mundial, WDI: esperanza de vida al nacer (SP.DYN.LE00.IN), CC BY 4.0',
             'url': 'https://data.worldbank.org/indicator/SP.DYN.LE00.IN?locations=CR-PE'},
            {'texto': 'UNESCO, Memoria del Mundo: abolición del ejército en Costa Rica',
             'url': 'https://en.unesco.org/memoryoftheworld/registry/209'},
        ],
    },
)

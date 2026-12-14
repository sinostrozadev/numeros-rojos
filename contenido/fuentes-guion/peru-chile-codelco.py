#!/usr/bin/env python3
"""Arma el largo Perú–Chile/Codelco (En Números Rojos, semana del 14-12-2026). Molde: Ecuador–Perú (lab/ecuador-peru-2026-12-07/guion.py).
   python3 guion.py > /home/santiago/projects/yt/numeros-rojos/contenido/backlog/tesis-peru-chile-codelco.json
Hechos sin número verificados (web, 2026-12-13): D. Leg. 674 (27-IX-1991) crea la COPRI; Telefónica compra CPT y Entel Perú en 1994;
Antamina se entrega al consorcio Inmet–Rio Algom (canadienses) el 6-IX-1996 y produce desde 2001; reforma constitucional del cobre
11-VII-1971; DL 1.350 (1976) crea Codelco; Ley 13.196 (1958, «reservada»; el 10 % de las ventas de Codelco al exterior viene de las reformas de 1973/1976) para las
FF. AA., derogada por la Ley 21.174 (2019); Codelco 2023: cobre propio más bajo desde 1998 (la empresa); Chile 2023: ~5,25 Mt, Codelco
~1,42 Mt con coligadas → la mayor parte es privada (Cochilco)."""
import json, re, sys

ID = 'pendiente-tesis-peru-chile-codelco'
P, C = 'PER', 'CHL'

def wdi(ind, paises, etiqueta, unidad, desde=None, hasta=None):
    d = {'fuente': 'wdi', 'indicador': ind, 'paises': paises, 'etiqueta': etiqueta, 'unidad': unidad}
    if desde: d['desde'] = desde
    if hasta: d['hasta'] = hasta
    return d

def cifra(texto, valor, datos, op, pais=None, paisB=None, anio=None, anioB=None, tol=None, umbral=None):
    c = {'datos': datos, 'operacion': op}
    for k, v in (('pais', pais), ('paisB', paisB), ('anio', anio), ('anioB', anioB), ('umbral', umbral)):
        if v is not None: c[k] = v
    out = {'texto': texto, 'valor': valor, 'calculo': c}
    if tol is not None: out['tolerancia'] = tol
    return out

def foto(archivo, busqueda, pie=None, dice=None, sangrado=True, alternativas=None):
    v = {'tipo': 'foto', 'busqueda': busqueda}
    if archivo: v['archivo'] = archivo
    if alternativas: v['alternativas'] = alternativas
    if pie: v['pie'] = pie
    if sangrado: v['sangrado'] = True
    if dice: v['dice'] = dice
    return v

def mapa(destacar, zoom=None, centro=None, etiquetas=None, acercar=False, dice=None, viaje=None, flechas=None):
    v = {'tipo': 'mapa', 'destacar': destacar}
    if flechas: v['flechas'] = [{k: x for k, x in (('desde', a), ('hasta', b), ('texto', t)) if x} for a, b, t in flechas]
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
LIMA, STGO = ('Lima', [-77.03, -12.05]), ('Santiago', [-70.65, -33.45])
ANTAMINA, CHUQUI, ESCONDIDA = ('Antamina', [-77.05, -9.54]), ('Chuquicamata', [-68.90, -22.29]), ('Escondida', [-69.07, -24.27])

KD = lambda a, b, p=(C, P): wdi('NY.GDP.PCAP.KD', list(p), 'Producción por persona (US$ constantes de 2015)', 'US$', a, b)
PPA = wdi('NY.GDP.PCAP.PP.KD', [C, P], 'Producción por persona (PPA, US$ internacionales de 2021)', 'US$', 2025, 2025)
IED = lambda a, b, p=(P, C): wdi('BX.KLT.DINV.WD.GD.ZS', list(p), 'Inversión extranjera directa que entra (% del PIB)', '%', a, b)
RENTA = wdi('NY.GDP.MINR.RT.ZS', [C, P], 'Rentas de la minería (% del PIB)', '%', 1995, 2021)
POBRE = wdi('SI.POV.UMIC', [P, C], 'Pobreza, línea del Banco Mundial para ingreso medio alto (% de la población)', '%', 2000, 2024)
POBRE_NAC = wdi('SI.POV.NAHC', [P], 'Pobreza según la línea oficial de Perú (INEI, % de la población)', '%', 2010, 2025)
CAIDA20 = wdi('NY.GDP.PCAP.KD.ZG', [C, P], 'Producción por persona (% anual)', '%', 2020, 2020)
METAL_C = wdi('TX.VAL.MMTL.ZS.UN', [C], 'Minerales y metales (% de las exportaciones de bienes)', '%', 1970, 1990)
METAL = wdi('TX.VAL.MMTL.ZS.UN', [P, C], 'Minerales y metales (% de las exportaciones de bienes)', '%', 2000, 2024)

# ------------------------------------------------------------------ gancho y promesa
gancho = {
    'texto': ('Áncash, Perú, septiembre de 1996. En lo alto de los Andes, el Estado peruano entrega el yacimiento de Antamina a dos mineras canadienses. '
              'En esos años privatiza buena parte de sus empresas: teléfonos, electricidad, minas. '
              'Chile también había vendido mucho en los ochenta, pero se guardó su gran minera estatal: Codelco. ¿A quién le fue mejor?'),
    'rotulo': 'ÁNCASH, SEPTIEMBRE DE 1996',
    'visuales': [
        foto('File:Botadero Sur de Antamina - panoramio.jpg', 'Antamina mine Peru', alternativas=['Antamina Huari Ancash', 'copper mine Peru open pit'], pie='Mina Antamina, Áncash, Perú'),
        mapa([P, C], zoom=2.8, centro=[-72.0, -24.0], etiquetas=[ANTAMINA, CHUQUI], dice='privatiza'),
        foto('File:Mina de Chuquicamata, Calama, Chile, 2016-02-01, DD 121.JPG', 'Chuquicamata mine Chile', alternativas=['Chuquicamata open pit', 'Codelco Chuquicamata'], pie='Mina de Chuquicamata, Calama, Chile (2016)', dice='Chile'),
    ],
}
promesa = ('La sospecha: la empresa que cada uno vendió o se guardó explica menos de lo que parece. '
           'Se puede poner a prueba con los dos países, año por año, empezando por una pregunta incómoda: si Chile no vendió Codelco, ¿por qué hoy la mayor parte de su cobre sale de minas privadas?')
promesaVisual = foto('File:Lima, Peru City -- Skyline (Miraflores).jpg', 'Lima Peru skyline Miraflores', alternativas=['Miraflores Lima coast', 'Lima Costa Verde'], pie='Lima, Perú (2013)')

# ------------------------------------------------------------------ capítulo 1
L60 = KD(1960, 1990)
cap1 = {'titulo': 'Chile vendió mucho, pero se guardó Codelco', 'escenas': [
    esc('planteamiento',
        'Primero, Chile. El 11 de julio de 1971, una reforma a la Constitución nacionaliza la gran minería del cobre, que hasta entonces explotaban empresas de Estados Unidos como Anaconda y Kennecott. Cinco años después, en 1976, el gobierno militar junta esas minas en una sola empresa del Estado: Codelco.',
        visual=foto(None, 'Sewell mining town Chile', alternativas=['Sewell Machali Chile', 'El Teniente mine Rancagua'], pie='Sewell, campamento de la mina El Teniente, Región de O\'Higgins'),
        rotulo={'texto': 'CODELCO, 1976', 'dice': 'Kennecott.'}),
    esc('relato',
        'Ese mismo gobierno, en la segunda mitad de los ochenta, privatiza buena parte de lo demás. Pasan a manos privadas la eléctrica Endesa, las telefónicas, la siderúrgica CAP, la salitrera Soquimich y la aerolínea LAN.',
        visual=iconos([('⚡', 'Endesa: electricidad', 'Endesa,'), ('☎️', 'Las telefónicas', 'telefónicas,'), ('🏭', 'CAP: acero', 'CAP,'), ('✈️', 'LAN: aerolínea', 'LAN.')], titulo='Chile privatiza, 1985–1989'),
        disposicion='completo'),
    esc('relato',
        'Codelco queda afuera de la venta, como la petrolera ENAP, Enami, BancoEstado y la ferroviaria EFE. Una ley reservada de 1958, reformada en los setenta, le entregaba a las Fuerzas Armadas una décima parte de lo que Codelco vendía en cobre al exterior. Esa ley recién se derogó en 2019.',
        visual=iconos([('🪨', 'Codelco sigue del Estado', 'afuera'), ('🔒', 'Ley reservada del cobre', 'reservada'), ('📜', 'Derogada en 2019', 'derogó')], titulo='Lo que no se vendió')),
    esc('dato',
        'Ahora, con qué partía cada uno. El Banco Mundial mide lo que produce cada persona en dólares de 2015, para que la inflación no engañe. En 1990, un chileno producía casi el doble que un peruano.',
        fuenteEnVoz=True,
        grafico=graf('comparacion', '1990: Chile adelante', KD(1990, 1990), 'Ahora,', destacar={'pais': C}, formato=USD),
        cifras=[cifra('casi el doble', 1.95, KD(1990, 1990), 'razon', pais=C, paisB=P, anio=1990)],
        sellos=[{'texto': '×1,95', 'pais': C, 'animo': 'feliz', 'dice': 'doble'}]),
    esc('dato',
        'Esa distancia es reciente. En 1975, con Chile en plena recesión, el peruano producía un 15 % más. Entre 1973 y 1990, lo que produce cada peruano cae un 25 %, entre la crisis de la deuda y la hiperinflación.',
        grafico=graf('lineas', 'Producción por persona, 1960–1990', L60, '1975,', destacar={'pais': P, 'anio': 1975, 'texto': '1975: Perú adelante'}, formato=USD,
                     anotaciones=[(1990, 'Chile, casi el doble', 'hiperinflación.')]),
        cifras=[cifra('un 15 % más', 1.15, L60, 'razon', pais=P, paisB=C, anio=1975),
                cifra('cae un 25 %', -25.3, L60, 'variacion', pais=P, anio=1973, anioB=1990)]),
    esc('dato',
        'Chile también cambia lo que exporta. En 1970, minerales y metales eran casi nueve de cada diez dólares que el país exportaba en bienes. En 1990, algo más de la mitad. El cobre pesa menos, aunque sigue mandando.',
        grafico=graf('area', 'Chile: minerales y metales en lo que exporta', METAL_C, 'exporta.', destacar={'pais': C, 'anio': 1990}, formato=PCT0,
                     anotaciones=[(1970, 'Casi 9 de cada 10', 'diez')]),
        cifras=[cifra('casi nueve de cada diez', 88.0, METAL_C, 'valor', pais=C, anio=1970),
                cifra('algo más de la mitad', 53.1, METAL_C, 'valor', pais=C, anio=1990)]),
    esc('giro',
        'Pero ojo con la palabra «guardó». En 1990 empieza a producir Escondida, una mina privada en Antofagasta. La inversión extranjera directa en Chile pasa de menos de 1 % de su economía en 1985 a más de 6 % en 1996. Hoy, la mayor parte del cobre chileno sale de minas privadas.',
        grafico=graf('area', 'Inversión extranjera que entra a Chile', IED(1980, 2000, (C,)), 'inversión', destacar={'pais': C, 'anio': 1996}, formato=PCT),
        visual=foto(None, 'Escondida mine Chile', alternativas=['Minera Escondida Antofagasta', 'Escondida copper mine aerial'], pie='Mina Escondida, Región de Antofagasta, Chile'),
        disposicion='dividido',
        cifras=[cifra('menos de 1 %', 0.80, IED(1980, 2000, (C,)), 'valor', pais=C, anio=1985),
                cifra('más de 6 %', 6.13, IED(1980, 2000, (C,)), 'valor', pais=C, anio=1996)],
        mascota={'pose': 'piensa', 'bocadillo': '¿Guardó todo el cobre?', 'dice': 'privadas.'}),
]}

# ------------------------------------------------------------------ capítulo 2
L90 = KD(1990, 2002)
cap2 = {'titulo': 'Perú, 1991: la gran venta', 'escenas': [
    esc('planteamiento',
        'Perú, en cambio, tenía mucho que vender. Entre 1968 y 1975, otro gobierno militar había estatizado el petróleo de Talara, las minas de Cerro de Pasco y el hierro de Marcona.',
        visual=mapa([P], zoom=4.6, centro=[-76.0, -9.5], etiquetas=[('Talara', [-81.27, -4.58]), ('Cerro de Pasco', [-76.26, -10.68]), ('Marcona', [-75.17, -15.35]), LIMA], acercar=True),
        rotulo={'texto': 'PERÚ, 1968–1975', 'dice': 'estatizado'}),
    esc('relato',
        'En septiembre de 1991, el gobierno de Alberto Fujimori crea por decreto la COPRI, la comisión que va a vender esas empresas. En 1992, Hierro Perú pasa a una siderúrgica china. En 1994, Telefónica de España se queda con las dos telefónicas del Estado. En 1996, Antamina.',
        visual=iconos([('⛏️', '1992: Hierro Perú', '1992,'), ('☎️', '1994: los teléfonos', 'Telefónica'), ('🏔️', '1996: Antamina', 'Antamina.')], titulo='Lo que pasó a privados')),
    esc('relato',
        'La Constitución de 1993 lo deja por escrito. El Estado peruano solo puede hacer empresa de forma subsidiaria y con una ley que lo autorice. No todo se vendió. La petrolera estatal Petroperú sigue siendo del Estado.',
        visual=foto(None, 'Palacio Legislativo Lima Peru', alternativas=['Congreso del Peru Lima building', 'Plaza Bolivar Lima congress'], pie='Palacio Legislativo, Lima'),
        rotulo={'texto': 'EMPRESA ESTATAL: SUBSIDIARIA', 'dice': 'subsidiaria'}),
    esc('dato',
        'Son datos del Banco Mundial. La inversión extranjera directa que entra a Perú pasa de prácticamente nada en 1990 a más de 7 % de su economía en 1994, el año de los teléfonos. Ese mismo año, Chile recibe un 4,5 %.',
        fuenteEnVoz=True,
        grafico=graf('lineas', 'Inversión extranjera directa que entra (% del PIB)', IED(1985, 2000), 'inversión', destacar={'pais': P, 'anio': 1994, 'texto': '1994: los teléfonos'}, formato=PCT),
        cifras=[cifra('más de 7 %', 7.33, IED(1985, 2000), 'valor', pais=P, anio=1994),
                cifra('un 4,5 %', 4.5, IED(1985, 2000), 'valor', pais=C, anio=1994)]),
    esc('relato',
        'Antamina es el caso más grande de esa década. Un consorcio de dos mineras canadienses gana la subasta en 1996, construye la mina en los Andes de Áncash y empieza a producir en 2001. Cobre y zinc, sobre todo.',
        visual=mapa([P], zoom=5.2, centro=[-77.0, -10.5], etiquetas=[ANTAMINA, LIMA], acercar=True),
        rotulo={'texto': 'ANTAMINA, 2001', 'dice': '2001.'}),
    esc('giro',
        'En la década de las ventas, Perú crece menos que Chile. Entre 1990 y 2002, lo que produce cada peruano sube un 26 %. Cada chileno, un 67 %. En 2002, el chileno ya produce más de dos veces y media.',
        grafico=graf('lineas', 'Producción por persona, 1990–2002', L90, 'década', destacar={'pais': C, 'anio': 2002, 'texto': '2002: ×2,6'}, formato=USD),
        cifras=[cifra('sube un 26 %', 25.6, L90, 'variacion', pais=P, anio=1990, anioB=2002),
                cifra('un 67 %', 66.5, L90, 'variacion', pais=C, anio=1990, anioB=2002),
                cifra('más de dos veces y media', 2.59, L90, 'razon', pais=C, paisB=P, anio=2002)],
        mascota={'pose': 'sorpresa', 'bocadillo': '¿Vendió y se alejó?', 'dice': 'menos'}),
    esc('reenganche',
        'Hasta 2002, la venta no había acortado la distancia. Lo que movió el marcador llegó de afuera, desde el otro lado del Pacífico.'),
]}

# ------------------------------------------------------------------ capítulo 3
L0213 = KD(2002, 2013)
cap3 = {'titulo': '2002 a 2013: los años en que Perú acortó distancia', 'escenas': [
    esc('planteamiento',
        'Desde comienzos de los dos mil, China pide metales como nunca. El precio del cobre sube, y en los Andes de los dos países se abren y se amplían minas.',
        visual=iconos([('🇨🇳', 'China pide metales', 'China'), ('📈', 'El cobre sube', 'precio'), ('⛏️', 'Minas nuevas y más grandes', 'minas.')], titulo='Desde 2002')),
    esc('dato',
        'El Banco Mundial estima cuánto deja la minería por sobre lo que cuesta sacar el mineral, como parte de cada economía. En Perú, en 2002, era menos de 1 %. En 2007, casi 13 %. En Chile, ese mismo año, casi 17 %.',
        fuenteEnVoz=True,
        grafico=graf('lineas', 'Lo que deja la minería (% de la economía)', RENTA, 'estima', destacar={'pais': P, 'anio': 2007, 'texto': '2007'}, formato=PCT),
        cifras=[cifra('menos de 1 %', 0.79, RENTA, 'valor', pais=P, anio=2002),
                cifra('casi 13 %', 12.6, RENTA, 'valor', pais=P, anio=2007),
                cifra('casi 17 %', 16.6, RENTA, 'valor', pais=C, anio=2007)]),
    esc('dato',
        'Con ese viento, Perú despega. Entre 2002 y 2013, lo que produce cada peruano sube un 77 %. Cada chileno, un 50 %. En esos años, Perú crece más rápido que Chile casi todos los años.',
        grafico=graf('barras', 'Cuánto subió cada uno, 2002–2013', L0213, 'despega.', destacar={'pais': P}, formato=USD),
        cifras=[cifra('sube un 77 %', 77.2, L0213, 'variacion', pais=P, anio=2002, anioB=2013),
                cifra('un 50 %', 49.6, L0213, 'variacion', pais=C, anio=2002, anioB=2013)],
        sellos=[{'texto': '+77 %', 'pais': P, 'animo': 'feliz', 'dice': '77'}]),
    esc('dato',
        'El metal vuelve a pesar en lo que venden afuera. Entre 2002 y 2007, minerales y metales pasan de unos 32 % a casi 50 % de las exportaciones de bienes de Perú. En Chile, de unos 41 % a unos 64 %.',
        grafico=graf('lineas', 'Minerales y metales en lo que exportan', METAL, 'metal', destacar={'pais': P, 'anio': 2007, 'texto': '2007'}, formato=PCT0),
        cifras=[cifra('unos 32 %', 32.0, METAL, 'valor', pais=P, anio=2002),
                cifra('casi 50 %', 49.6, METAL, 'valor', pais=P, anio=2007),
                cifra('unos 41 %', 40.6, METAL, 'valor', pais=C, anio=2002),
                cifra('unos 64 %', 64.3, METAL, 'valor', pais=C, anio=2007)]),
    esc('dato',
        'La distancia se achica. En 2002, el chileno producía más de dos veces y media lo que el peruano. En 2013, menos de 2,2 veces. Es el tramo en que Perú le descuenta más a Chile desde 1990.',
        grafico=graf('lineas', 'La distancia se achica', KD(1995, 2015), 'achica.', destacar={'pais': P, 'anio': 2013, 'texto': '2013: ×2,2'}, formato=USD),
        cifras=[cifra('más de dos veces y media', 2.59, KD(1995, 2015), 'razon', pais=C, paisB=P, anio=2002),
                cifra('menos de 2,2 veces', 2.19, KD(1995, 2015), 'razon', pais=C, paisB=P, anio=2013)]),
    esc('relato',
        'Las minas que empujan ese salto en Perú son privadas: Antamina en Áncash, la ampliación de Cerro Verde en Arequipa y las minas de Southern en Tacna y Moquegua. El Estado cobra impuestos y regalías, pero no es el dueño.',
        visual=iconos([('⛏️', 'Antamina, Áncash', 'Antamina'), ('⛏️', 'Cerro Verde, Arequipa', 'Cerro'), ('⛏️', 'Toquepala y Cuajone, sur', 'Southern')], titulo='Minas privadas en Perú')),
    esc('relato',
        'Hay un detalle en ese gráfico: el viento sopló para los dos. Chile, con Codelco y con sus minas privadas, también vivió su mejor década de cobre caro.',
        visual=mapa([P, C], zoom=2.8, centro=[-72.0, -24.0], etiquetas=[ANTAMINA, CHUQUI, ESCONDIDA], acercar=True)),
    esc('giro',
        'Y aquí, un matiz que pesa. La pobreza baja fuerte en Perú. Con la línea que el Banco Mundial usa para países de ingreso medio alto, en 2004 eran pobres casi dos de cada tres peruanos. En 2019, uno de cada tres. En Chile, con la misma vara, se pasa de un 43 % en 2003 a un 9 % en 2017.',
        grafico=graf('lineas', 'Pobreza con la misma vara (% de la población)', POBRE, 'pobreza', destacar={'pais': P, 'anio': 2019, 'texto': '2019'}, formato=PCT0),
        cifras=[cifra('casi dos de cada tres', 64.3, POBRE, 'valor', pais=P, anio=2004),
                cifra('uno de cada tres', 33.6, POBRE, 'valor', pais=P, anio=2019),
                cifra('un 43 %', 43.2, POBRE, 'valor', pais=C, anio=2003),
                cifra('un 9 %', 9.0, POBRE, 'valor', pais=C, anio=2017)],
        mascota={'pose': 'piensa', 'bocadillo': '¿Y Chile?', 'dice': 'Chile,'}),
    esc('reenganche',
        'Desde 2012, el precio del cobre baja. Ahí se ve cuánto del avance era del metal y cuánto de cada país.'),
]}

# ------------------------------------------------------------------ capítulo 4
L14 = KD(2014, 2025)
LTOT = KD(1990, 2025)
cap4 = {'titulo': 'Desde 2014: el partido entero', 'escenas': [
    esc('planteamiento',
        'Desde 2014, el cobre ya no sube como antes. Sin el viento a favor, ¿cuál de los dos aguanta mejor? Los dos vendieron mucho. Solo uno conserva una gran minera estatal.',
        visual=foto(None, 'Santiago Chile skyline Costanera Center', alternativas=['Santiago de Chile skyline Andes', 'Sanhattan Santiago Chile'], pie='Santiago de Chile')),
    esc('dato',
        'Según el Banco Mundial, de 2014 a 2025 lo que produce cada chileno sube un 12 %. Cada peruano, un 13 %. Once años y prácticamente un empate.',
        fuenteEnVoz=True,
        grafico=graf('barras', 'Cuánto subió cada uno, 2014–2025', L14, 'Banco', destacar={'pais': P}, formato=USD),
        cifras=[cifra('sube un 12 %', 12.2, L14, 'variacion', pais=C, anio=2014, anioB=2025),
                cifra('un 13 %', 12.9, L14, 'variacion', pais=P, anio=2014, anioB=2025)],
        rotulo={'texto': '12 % CONTRA 13 %', 'dice': 'empate.'}),
    esc('dato',
        'En 2020, la pandemia les pega a los dos. Chile pierde un 7 % por persona. Perú, un 12 %.',
        grafico=graf('barras', '2020: cuánto cayó cada uno', CAIDA20, 'pandemia', destacar={'pais': P}, formato=PCT),
        cifras=[cifra('pierde un 7 %', -6.98, CAIDA20, 'valor', pais=C, anio=2020),
                cifra('un 12 %', -12.0, CAIDA20, 'valor', pais=P, anio=2020)]),
    esc('dato',
        'Y la pobreza peruana, con la medida oficial del INEI, vuelve a subir. Era uno de cada cinco en 2019. En 2024 llega a casi 28 %.',
        grafico=graf('area', 'Perú: pobreza según el INEI', POBRE_NAC, 'pobreza', destacar={'pais': P, 'anio': 2024}, formato=PCT0),
        cifras=[cifra('uno de cada cinco', 20.2, POBRE_NAC, 'valor', pais=P, anio=2019),
                cifra('casi 28 %', 27.6, POBRE_NAC, 'valor', pais=P, anio=2024)]),
    esc('dato',
        'La inversión extranjera también cambió de lado. A mediados de los noventa, en los años de las ventas, entraba más a Perú. En 2023, la que llega a Chile equivale a más de 5 % de su economía, y la que llega a Perú, a menos de 2 %.',
        grafico=graf('lineas', 'Inversión extranjera directa que entra (% del PIB)', IED(2010, 2025), 'inversión', destacar={'pais': C, 'anio': 2023, 'texto': '2023'}, formato=PCT),
        cifras=[cifra('más de 5 %', 5.72, IED(2010, 2025), 'valor', pais=C, anio=2023),
                cifra('menos de 2 %', 1.64, IED(2010, 2025), 'valor', pais=P, anio=2023)]),
    esc('relato',
        'Guardarse una empresa tampoco garantiza nada. En 2023, Codelco produjo su menor cantidad de cobre propio desde 1998, con las cifras de la propia empresa. Su peso dentro del cobre chileno lleva décadas bajando.',
        visual=iconos([('📉', '2023: lo menor desde 1998', 'menor'), ('🏗️', 'Más cobre privado', 'peso')], titulo='Codelco, hoy')),
    esc('dato',
        'Corregido por lo que cuestan las cosas en cada país, en 2025 un chileno produce unos 30.900 dólares al año y un peruano, unos 16.100. Casi el doble.',
        grafico=graf('comparacion', '2025, a precios comparables', PPA, 'Corregido', destacar={'pais': C}, formato=USD),
        cifras=[cifra('unos 30.900 dólares', 30863, PPA, 'valor', pais=C, anio=2025),
                cifra('unos 16.100', 16079, PPA, 'valor', pais=P, anio=2025),
                cifra('Casi el doble', 1.92, PPA, 'razon', pais=C, paisB=P, anio=2025)]),
    esc('giro',
        'En el partido entero, desde 1990, el resultado no favorece a Perú. Lo que produce cada chileno sube un 182 %. Cada peruano, un 155 %. Medida en dólares de 2015, la distancia de hoy es algo mayor que la de 1990.',
        grafico=graf('lineas', 'El partido entero, 1990–2025', LTOT, 'entero,', destacar={'pais': C, 'anio': 2025, 'texto': '2025: ×2,2'}, formato=USD,
                     anotaciones=[(2013, 'Perú acorta', 'Perú.')]),
        cifras=[cifra('sube un 182 %', 181.7, LTOT, 'variacion', pais=C, anio=1990, anioB=2025),
                cifra('un 155 %', 154.6, LTOT, 'variacion', pais=P, anio=1990, anioB=2025),
                cifra('algo mayor que la de 1990', 2.16, LTOT, 'razon', pais=C, paisB=P, anio=2025)],
        sellos=[{'texto': '+182 %', 'pais': C, 'animo': 'feliz', 'dice': '182'}, {'texto': '+155 %', 'pais': P, 'animo': 'triste', 'dice': '155'}]),
    esc('significado',
        'Qué significa esto para alguien que vive en Lima o en Santiago. Perú vendió y tuvo una década en que creció más rápido que Chile y bajó mucho su pobreza. Chile también vendió mucho, se quedó con Codelco, abrió su cobre a mineras privadas y desde 1990 creció más. Ninguno de los dos se explica por una sola empresa. Si vives en Lima, tu país acortó distancia cuando el cobre ayudó. Si vives en Santiago, tu ventaja viene de antes y no creció sola. Qué habría pasado con un Perú que no vendía, no lo sé, y los datos tampoco lo dicen.',
        visual=mapa([P, C], zoom=2.8, centro=[-72.0, -24.0], etiquetas=[LIMA, STGO], viaje={'desde': P, 'hasta': C, 'dice': 'Santiago.'}),
        rotulo={'texto': 'UNA EMPRESA NO LO EXPLICA', 'dice': 'Ninguno'}),
    esc('reenganche', 'Queda un número.'),
]}

numero = {
    'texto': 'Es 56 %. En 2024, de cada cien dólares que Chile vendió al mundo en bienes, unos 56 fueron minerales y metales. En Perú, que vendió sus minas estatales, unos 48. El que se guardó la minera estatal depende todavía más de lo que sale de la tierra.',
    'grafico': graf('comparacion', 'Minerales y metales en las exportaciones, 2024', wdi('TX.VAL.MMTL.ZS.UN', [C, P], 'Minerales y metales (% de las exportaciones de bienes)', '%', 2024, 2024), '56', destacar={'pais': C}, formato=PCT),
    'cifras': [cifra('Es 56 %', 55.7, METAL, 'valor', pais=C, anio=2024),
               cifra('unos 56 fueron', 55.7, METAL, 'valor', pais=C, anio=2024),
               cifra('unos 48', 47.8, METAL, 'valor', pais=P, anio=2024)],
}

props = {
    'id': ID,
    'cabecera': 'PERÚ Y CHILE · 1960–2025',
    'gancho': gancho,
    'promesa': promesa,
    'promesaVisual': promesaVisual,
    'indice': ['Codelco, 1971', 'Perú, 1991', 'El cobre caro', 'Desde 2014'],
    'estructura': 'comparacion',
    'capitulos': [cap1, cap2, cap3, cap4],
    'numeroQueNadieMira': numero,
    'remate': 'Perú vendió mucho y una década creció más rápido. Chile vendió mucho, menos Codelco, y sigue produciendo casi el doble.',
    'siguiente': 'Perú y Bolivia comparten el lago Titicaca y la misma cordillera. ¿Por qué a uno le fue mejor que al otro?',
    'miniatura': {'texto': '¿QUIÉN GANÓ?'},
    'fuentes': [
        {'texto': 'Banco Mundial, WDI: PIB por persona en US$ constantes de 2015 (NY.GDP.PCAP.KD) y en PPA (NY.GDP.PCAP.PP.KD), crecimiento por persona (NY.GDP.PCAP.KD.ZG), CC BY 4.0', 'url': 'https://data.worldbank.org/indicator/NY.GDP.PCAP.KD'},
        {'texto': 'Banco Mundial, WDI: inversión extranjera directa (BX.KLT.DINV.WD.GD.ZS), rentas mineras (NY.GDP.MINR.RT.ZS), minerales y metales en exportaciones (TX.VAL.MMTL.ZS.UN), CC BY 4.0', 'url': 'https://data.worldbank.org/indicator/BX.KLT.DINV.WD.GD.ZS'},
        {'texto': 'Banco Mundial, WDI: pobreza con línea de ingreso medio alto (SI.POV.UMIC) y línea nacional de Perú, INEI (SI.POV.NAHC), CC BY 4.0', 'url': 'https://data.worldbank.org/indicator/SI.POV.UMIC'},
        {'texto': 'MEF Perú: Decreto Legislativo 674 (1991), crea la COPRI', 'url': 'https://www.mef.gob.pe/contenidos/inv_privada/normas/inv_priv/D_Leg_674.pdf'},
        {'texto': 'BCN Chile: Ley 21.174 (2019), deroga la Ley Reservada del Cobre', 'url': 'https://www.bcn.cl/leychile/navegar?idNorma=1136740'},
        {'texto': 'Codelco: historia (nacionalización de 1971, creación en 1976) y resultados 2023', 'url': 'https://www.codelco.com/historia/prontus_codelco/2011-02-25/103555.html'},
    ],
}

descripcion = '''¿Le fue mejor a Perú, que vendió buena parte de sus empresas en los noventa, o a Chile, que privatizó mucho en los ochenta pero se quedó con Codelco?

De la entrega de Antamina en 1996 a la nacionalización del cobre chileno en 1971, y treinta y cinco años de datos del Banco Mundial con la misma vara para los dos. En 1990 un chileno producía casi el doble que un peruano; entre 2002 y 2013 Perú creció más rápido y acortó la distancia; desde 1990, en el partido entero, Chile creció más.
El dato que más sorprende: en 2024, minerales y metales eran el 56 % de lo que Chile vendía en bienes al mundo, y el 48 % en Perú. El que guardó su minera estatal depende más de sus minas.

Fuentes:
- Banco Mundial, WDI (CC BY 4.0): NY.GDP.PCAP.KD, NY.GDP.PCAP.PP.KD, NY.GDP.PCAP.KD.ZG, BX.KLT.DINV.WD.GD.ZS, NY.GDP.MINR.RT.ZS, TX.VAL.MMTL.ZS.UN, SI.POV.UMIC, SI.POV.NAHC https://data.worldbank.org
- MEF Perú, Decreto Legislativo 674 (COPRI, 1991) https://www.mef.gob.pe
- BCN Chile, Ley 21.174 (2019) https://www.bcn.cl
- Codelco, historia y resultados 2023 https://www.codelco.com

Voz sintetizada. Guion, gráficos y montaje propios a partir de datos abiertos; fotos de Wikimedia Commons con su crédito abajo.
No es asesoría financiera: el video describe lo que muestran los datos.'''

guion = {'plantilla': 'tesis', 'id': ID, 'titulo': 'Chile guardó Codelco y Perú vendió. ¿Quién ganó?', 'descripcion': descripcion,
         'hashtags': ['#peru', '#chile', '#codelco', '#economia', '#datos'], 'props': props}

# ---- chequeo local: cada `dice` es palabra literal de su texto
def tokens(t): return t.split()
def chk(texto, d, donde):
    if d and d not in tokens(texto): print(f'DICE NO LITERAL [{donde}]: {d!r}', file=sys.stderr)
for v in gancho['visuales']: chk(gancho['texto'], v.get('dice'), 'gancho')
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

#!/usr/bin/env python3
"""Arma el largo Perú–Bolivia (En Números Rojos). Molde: Ecuador–Perú (lab/ecuador-peru-2026-12-07/guion.py), a su vez de Haití.
   python3 guion.py > /home/santiago/projects/yt/numeros-rojos/contenido/backlog/tesis-peru-bolivia.json"""
import json, re, sys

ID = 'pendiente-tesis-bolivia-gas'
P, B = 'PER', 'BOL'

def wdi(ind, paises, etiqueta, unidad, desde=None, hasta=None):
    d = {'fuente': 'wdi', 'indicador': ind, 'paises': paises, 'etiqueta': etiqueta, 'unidad': unidad}
    if desde: d['desde'] = desde
    if hasta: d['hasta'] = hasta
    return d

def manual(ind, paises, etiqueta, unidad, valores, fuenteTexto, fuenteUrl):
    return {'fuente': 'manual', 'indicador': ind, 'paises': paises, 'etiqueta': etiqueta, 'unidad': unidad,
            'valores': valores, 'fuenteTexto': fuenteTexto, 'fuenteUrl': fuenteUrl}

def cifra(texto, valor, datos, op, pais=None, paisB=None, anio=None, anioB=None, tol=None, umbral=None):
    c = {'datos': datos, 'operacion': op}
    for k, v in (('pais', pais), ('paisB', paisB), ('anio', anio), ('anioB', anioB), ('umbral', umbral)):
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
LIMA, LAPAZ, ELALTO, SCZ, PUNO = ('Lima', [-77.03, -12.05]), ('La Paz', [-68.15, -16.50]), ('El Alto', [-68.19, -16.51]), ('Santa Cruz', [-63.18, -17.78]), ('Puno', [-70.02, -15.84])
CENTRO2 = [-71.5, -13.5]

KD = lambda a, b, p=(P, B): wdi('NY.GDP.PCAP.KD', list(p), 'Producción por persona (US$ constantes de 2015)', 'US$', a, b)
PPA = lambda a, b, p=(P, B): wdi('NY.GDP.PCAP.PP.KD', list(p), 'Producción por persona (PPA, US$ internacionales de 2021)', 'US$', a, b)
IPC = lambda a, b, p=(P, B): wdi('FP.CPI.TOTL.ZG', list(p), 'Inflación (precios al consumidor, % anual)', '%', a, b)
CREC = lambda a, b, p=(B,): wdi('NY.GDP.PCAP.KD.ZG', list(p), 'Producción por persona (% anual)', '%', a, b)
POB = wdi('SP.POP.TOTL', [P, B], 'Población', 'personas', 1990, 2025)
IED = lambda a, b, p=(P, B): wdi('BX.KLT.DINV.WD.GD.ZS', list(p), 'Inversión extranjera directa (% del PIB)', '%', a, b)
EXP = wdi('NE.EXP.GNFS.ZS', [B, P], 'Exportaciones (% del PIB)', '%', 2000, 2024)
RES = wdi('FI.RES.TOTL.CD', [B], 'Reservas internacionales (US$ corrientes)', 'US$', 2000, 2014)
RENTAS = wdi('NY.GDP.TOTL.RT.ZS', [B], 'Rentas de recursos naturales (% del PIB)', '%', 2004, 2021)
MESES = lambda a, b, p=(B,): wdi('FI.RES.TOTL.MO', list(p), 'Reservas en meses de importaciones', 'meses', a, b)
POBR = lambda a, b, p=(B, P): wdi('SI.POV.UMIC', list(p), 'Pobreza (US$ 8,30/día, PPA 2021)', '% de la población', a, b)
POBN = lambda a, b, p: wdi('SI.POV.NAHC', list(p), 'Pobreza (línea nacional de cada país)', '% de la población', a, b)
GINI = lambda a, b, p=(B, P): wdi('SI.POV.GINI', list(p), 'Índice de Gini (0 = igualdad total)', '0–100', a, b)
FX_B = wdi('PA.NUS.FCRF', [B], 'Tipo de cambio oficial (bolivianos por dólar)', 'bolivianos', 2005, 2025)

URL_BCB = 'https://www.bcb.gob.bo/webdocs/11_comunicados/5feb26%20CP%205%20RI%20%282%29.pdf'
RIN = manual('rin-bcb', [B], 'Reservas internacionales netas del BCB (millones de US$, cierre de año)', 'millones de US$',
             {B: [[2014, 15122.8], [2024, 1976.5], [2025, 3713.2]]},
             'Banco Central de Bolivia: RIN al cierre de 2014, 2024 y 2025 (CP 5/2026, 5-II-2026)', URL_BCB)
URL_INE = 'https://www.ine.gob.bo/index.php/el-indice-de-precios-al-consumidor-registro-una-variacion-positiva-en-diciembre-2025/'
IPC_INE = manual('ipc-ine-bolivia-2025', [B], 'IPC Bolivia, variación acumulada del año (%)', '%',
                 {B: [[2025, 20.40]]}, 'INE Bolivia: IPC, variación acumulada enero–diciembre de 2025 (6-I-2026)', URL_INE)
RESP = wdi('FI.RES.TOTL.CD', [P], 'Reservas internacionales (US$ corrientes)', 'US$', 2014, 2024)

# ------------------------------------------------------------------ gancho y promesa
gancho = {
    'texto': ('La Paz, 1 de mayo de 2006. Evo Morales firma el decreto que nacionaliza el gas y el petróleo, y ese mismo día entran soldados a los campos de gas. '
              'En Perú, el gas de Camisea seguía en manos de un consorcio privado. '
              'Y Perú llevaba dieciséis años abriendo su economía y vendiendo empresas del Estado. ¿A quién le fue mejor?'),
    'rotulo': 'LA PAZ, 1 DE MAYO DE 2006',
    'visuales': [
        foto('File:Bolivia - La Paz - Plaza Murillo - palazzo del governo.jpg', 'Palacio de Gobierno Plaza Murillo La Paz',
             alternativas=['Plaza Murillo La Paz', 'Palacio Quemado La Paz'], pie='Palacio de Gobierno, plaza Murillo, La Paz'),
        mapa([P, B], zoom=4.3, centro=CENTRO2, etiquetas=[LIMA, LAPAZ], dice='Perú'),
    ],
}
promesa = ('Mi sospecha es que el marcador depende del año en que lo mires. Bolivia creció rápido justo después del decreto, y Perú también. '
           'La voy a poner a prueba con los dos países, con la misma vara, desde 1990 hasta 2025.')
promesaVisual = foto('File:Balsas en el lago Titicaca desde el lado boliviana.jpg', 'Lake Titicaca reed boats', alternativas=['Lago Titicaca Puno', 'Lake Titicaca Bolivia'],
                     pie='Lago Titicaca, frontera entre Perú y Bolivia')

# ------------------------------------------------------------------ capítulo 1
cap1 = {'titulo': 'Perú, 1990: abrir la economía de golpe', 'escenas': [
    esc('planteamiento',
        'Primero, la línea de partida. Perú y Bolivia comparten el lago Titicaca y buena parte del altiplano. Perú tiene hoy más de treinta y cuatro millones de habitantes. Bolivia tiene unos doce millones y medio. Por eso no comparo economías enteras, sino lo que produce cada persona.',
        visual=mapa([P, B], zoom=4.3, centro=CENTRO2, etiquetas=[LIMA, PUNO, LAPAZ, SCZ], acercar=True),
        cifras=[cifra('más de treinta y cuatro millones', 34576665, POB, 'valor', pais=P, anio=2025),
                cifra('unos doce millones y medio', 12500000, POB, 'valor', pais=B, anio=2025)]),
    esc('dato',
        'El Banco Mundial lo mide corrigiendo por lo que cuestan las cosas en cada país. En 1990, un peruano producía unos 6.300 dólares al año. Un boliviano, unos 6.200. Prácticamente lo mismo.',
        fuenteEnVoz=True,
        grafico=graf('comparacion', '1990: dos vecinos empatados', PPA(1990, 1990), 'Banco', destacar={'pais': P}, formato=USD),
        cifras=[cifra('unos 6.300 dólares', 6316, PPA(1990, 1990), 'valor', pais=P, anio=1990),
                cifra('unos 6.200', 6247, PPA(1990, 1990), 'valor', pais=B, anio=1990),
                cifra('Prácticamente lo mismo', 1.0, PPA(1990, 1990), 'razon', pais=P, paisB=B, anio=1990)],
        rotulo={'texto': '1990: EMPATE', 'dice': 'Prácticamente'}),
    esc('dato',
        'Perú llega a 1990 con los precios fuera de control. Ese año, la inflación al consumidor pasa de 7.000 %. El 8 de agosto, el gobierno de Alberto Fujimori sube de golpe los precios que controlaba el Estado. En Lima lo llaman el fujishock.',
        grafico=graf('area', 'Precios al consumidor en Perú', IPC(1985, 1995, (P,)), 'precios', destacar={'pais': P, 'anio': 1990, 'texto': '1990: más de 7.000 %'},
                     formato={'sufijo': ' %', 'decimales': 0, 'escala': 'log'}),
        cifras=[cifra('pasa de 7.000 %', 7481.7, IPC(1985, 1995, (P,)), 'valor', pais=P, anio=1990)],
        rotulo={'texto': 'EL FUJISHOCK', 'dice': 'fujishock.'}),
    esc('relato',
        'Después viene la apertura. Bajan los aranceles, el precio del dólar queda libre y, desde 1991, el Estado pone en venta sus empresas. En 1994, la compañía telefónica estatal pasa a manos de la española Telefónica.',
        visual=iconos([('📦', 'Aranceles más bajos', 'aranceles,'), ('💵', 'Dólar sin precio fijo', 'dólar'), ('🏭', 'Empresas del Estado en venta', 'venta')], titulo='Perú, 1990–1994')),
    esc('relato',
        'Las minas también cambian de dueño. Una es Cerro Verde, en Arequipa, que pasa a manos privadas en los noventa y hoy es una de las minas de cobre más grandes del país.',
        visual=foto('File:Cerro Verde mine Peru.jpg', 'Cerro Verde mine Peru', alternativas=['Cerro Verde Arequipa copper mine', 'open pit copper mine Peru'], pie='Mina Cerro Verde, Arequipa, Perú'),
        rotulo={'texto': 'CERRO VERDE, AREQUIPA', 'dice': 'cobre'}),
    esc('relato',
        'Falta la pieza del dinero. La Constitución de 1993 le prohíbe al Banco Central de Reserva prestarle plata al gobierno. El gasto del Estado deja de pagarse imprimiendo billetes. Desde 2006, ese banco lo preside Julio Velarde.',
        visual=iconos([('🏦', 'Sin préstamos al gobierno', 'prohíbe', 'no'), ('🖨️', 'Sin imprimir para gastar', 'imprimiendo'), ('👤', 'Velarde, desde 2006', 'Velarde.')], titulo='El Banco Central de Reserva')),
    esc('dato',
        'La inversión de empresas de afuera llega rápido. En 1994, la que entra a Perú equivale a más del 7 % de su economía, cuando a comienzos de la década casi no llegaba.',
        grafico=graf('barras', 'Inversión extranjera que entra a Perú', IED(1988, 2000, (P,)), 'inversión', destacar={'pais': P, 'anio': 1994}, formato=PCT),
        cifras=[cifra('más del 7 %', 7.3, IED(1988, 2000, (P,)), 'valor', pais=P, anio=1994)]),
    esc('giro',
        'Pero Bolivia no estaba en la vereda de enfrente. En 1985 tuvo su propia hiperinflación, de casi 12.000 %, y abrió su economía con el Decreto 21060. En los noventa entregó a socios privados sus grandes empresas, incluida la petrolera YPFB. En 1999, la inversión extranjera que entraba a Bolivia superaba el 12 % de su economía.',
        grafico=graf('lineas', 'Inversión extranjera, Perú y Bolivia', IED(1985, 2005), 'Bolivia', destacar={'pais': B, 'anio': 1999, 'texto': '1999: Bolivia, más del 12 %'}, formato=PCT),
        cifras=[cifra('casi 12.000 %', 11749.6, IPC(1985, 1985, (B,)), 'valor', pais=B, anio=1985),
                cifra('superaba el 12 %', 12.2, IED(1985, 2005), 'valor', pais=B, anio=1999)],
        mascota={'pose': 'sorpresa', 'bocadillo': '¿Bolivia también abrió?', 'dice': 'vereda'}),
]}

# ------------------------------------------------------------------ capítulo 2
cap2 = {'titulo': 'Bolivia, 2006: el gas vuelve al Estado', 'escenas': [
    esc('planteamiento',
        'El cambio boliviano llega veinte años después de su ajuste. En octubre de 2003, las protestas contra un plan para exportar gas por un puerto de Chile dejan decenas de muertos en El Alto y La Paz. El presidente renuncia. En diciembre de 2005 gana Evo Morales.',
        visual=mapa([B, 'CHL'], zoom=5.5, centro=[-67.5, -17.5], etiquetas=[ELALTO, LAPAZ, ('Arica', [-70.31, -18.48])], acercar=True),
        rotulo={'texto': 'EL ALTO, OCTUBRE DE 2003', 'dice': 'Alto'}),
    esc('relato',
        'El decreto de mayo de 2006 les da a las petroleras extranjeras un plazo para firmar contratos nuevos con YPFB. Las que no firman, no pueden seguir operando. Firman todas las grandes, y el Estado pasa a quedarse con una parte mucho mayor de lo que deja el gas.',
        visual=iconos([('📜', 'Contratos nuevos con YPFB', 'contratos'), ('⛔', 'Sin contrato, fuera', 'operando.', 'no'), ('🔥', 'Más renta para el Estado', 'Estado')], titulo='Decreto 28701')),
    esc('relato',
        'Perú hizo lo contrario. Su gas de Camisea, en Cusco, lo explota desde 2004 un consorcio privado que opera Pluspetrol, con licencia del año 2000. El Estado cobra regalías, y una parte vuelve a Cusco como canon.',
        visual=mapa([P], zoom=5.2, centro=[-74.5, -12.0], etiquetas=[('Camisea', [-72.94, -11.86]), LIMA], acercar=True, dice='Camisea,'),
        rotulo={'texto': 'CAMISEA, CUSCO', 'dice': 'Cusco,'}),
    esc('relato',
        'Lo incómodo: el gasoducto para llevar ese gas al sur se firmó en 2014, y en 2017 el Estado terminó la concesión. En 2025 seguía pagando la custodia de lo que quedó.',
        visual=iconos([('🔵', 'Gasoducto al sur, 2014', 'firmó'), ('⛔', 'Concesión terminada en 2017', 'terminó', 'no'), ('🧾', '2025: custodia del Estado', 'custodia')], titulo='Gasoducto Sur Peruano')),
    esc('dato',
        'El momento ayuda. El gas y los minerales suben de precio, y Brasil y Argentina compran gas boliviano. Según el Banco Mundial, en 2012 lo que Bolivia exporta llega a casi la mitad de su economía.',
        fuenteEnVoz=True,
        grafico=graf('lineas', 'Lo que cada país vende afuera', EXP, 'momento', destacar={'pais': B, 'anio': 2012, 'texto': '2012: 47 %'}, formato=PCT0),
        cifras=[cifra('casi la mitad', 47.2, EXP, 'valor', pais=B, anio=2012)]),
    esc('dato',
        'Con esos ingresos, el banco central boliviano junta dólares. Sus reservas pasan de menos de dos mil millones de dólares en 2005 a más de quince mil millones en 2014.',
        grafico=graf('area', 'Las reservas de Bolivia en el auge', RES, 'ingresos,', destacar={'pais': B, 'anio': 2014}, formato={'prefijo': 'US$ '}),
        cifras=[cifra('menos de dos mil millones', 1790000000, RES, 'valor', pais=B, anio=2005),
                cifra('más de quince mil millones', 15130000000, RES, 'valor', pais=B, anio=2014)],
        ),
    esc('relato',
        'Parte de esa plata se ve en la calle. En 2014 se inaugura Mi Teleférico, que une La Paz con El Alto por el aire. Antes, en 2006 y 2008, habían nacido un bono para escolares y una renta para los mayores de sesenta años.',
        visual=foto('File:Línea Roja de Mi Teleférico en La Paz, Bolivia.jpg', 'Mi Teleferico La Paz', alternativas=['Mi Teleferico El Alto', 'La Paz cable car'], pie='Línea Roja de Mi Teleférico, La Paz'),
        rotulo={'texto': 'MI TELEFÉRICO, 2014', 'dice': 'Alto'}),
    esc('dato',
        'La pobreza baja rápido. Con la línea del Banco Mundial de 8,30 dólares al día, corregida por precios, en 2006 era pobre casi el 45 % de los bolivianos. En 2014, menos del 23 %.',
        grafico=graf('lineas', 'Bolivia: pobreza con 8,30 dólares al día', POBR(2004, 2014, (B,)), 'pobreza', destacar={'pais': B, 'anio': 2014}, formato=PCT0),
        cifras=[cifra('casi el 45 %', 44.6, POBR(2004, 2014, (B,)), 'valor', pais=B, anio=2006),
                cifra('menos del 23 %', 22.6, POBR(2004, 2014, (B,)), 'valor', pais=B, anio=2014)]),
    esc('dato',
        'También se achica la distancia entre ricos y pobres. El índice de Gini mide la desigualdad: cero sería que todos ganan lo mismo. En Bolivia cae de casi 57 en 2006 a menos de 48 en 2014.',
        grafico=graf('lineas', 'Desigualdad en Bolivia (Gini)', GINI(2005, 2014, (B,)), 'achica', destacar={'pais': B}, formato={'decimales': 0}),
        cifras=[cifra('de casi 57', 56.7, GINI(2005, 2014, (B,)), 'valor', pais=B, anio=2006),
                cifra('a menos de 48', 47.8, GINI(2005, 2014, (B,)), 'valor', pais=B, anio=2014)]),
    esc('giro',
        'Ahora el otro lado de la cuenta. A Perú también le tocó un auge, el del cobre, y en esos mismos años creció más rápido por persona. Entre 2006 y 2014, lo que produce cada boliviano sube casi un tercio. Lo que produce cada peruano, casi la mitad.',
        grafico=graf('barras', 'Cuánto subió cada uno, 2006–2014', KD(2006, 2014), 'cuenta.', destacar={'pais': P}, formato=USD),
        cifras=[cifra('casi un tercio', 30.6, KD(2006, 2014), 'variacion', pais=B, anio=2006, anioB=2014),
                cifra('casi la mitad', 49.2, KD(2006, 2014), 'variacion', pais=P, anio=2006, anioB=2014)],
        mascota={'pose': 'piensa', 'bocadillo': '¿Los dos ganaban?', 'dice': 'cobre,'}),
    esc('reenganche',
        'Hasta 2014, a los dos les iba bien. Ese año se derrumbó el precio de lo que vendía Bolivia, y el país decidió no tocar su moneda.'),
]}

# ------------------------------------------------------------------ capítulo 3
cap3 = {'titulo': 'Bolivia sin dólares: de 2014 a la crisis', 'escenas': [
    esc('planteamiento',
        'Desde noviembre de 2011, el boliviano está fijo frente al dólar: unos 6,9 por cada dólar, durante casi quince años. Para la gente, eso significó precios quietos. Para el banco central, una promesa que había que pagar con reservas.',
        visual=iconos([('🔒', 'Cambio fijo desde 2011', 'fijo'), ('🛒', 'Precios quietos', 'precios'), ('🏦', 'Se paga con reservas', 'reservas.')], titulo='La moneda boliviana'),
        cifras=[cifra('unos 6,9 por cada dólar', 6.91, FX_B, 'valor', pais=B, anio=2015)]),
    esc('dato',
        'El golpe llega en 2015. Según el Banco Mundial, lo que Bolivia gana por sus recursos naturales pasa de un 14 % de su economía en 2011 a menos de 3 % en 2016.',
        fuenteEnVoz=True,
        grafico=graf('area', 'Lo que dejan los recursos naturales a Bolivia', RENTAS, 'golpe', destacar={'pais': B, 'anio': 2016}, formato=PCT0),
        cifras=[cifra('de un 14 %', 14.0, RENTAS, 'valor', pais=B, anio=2011),
                cifra('a menos de 3 %', 2.97, RENTAS, 'valor', pais=B, anio=2016)]),
    esc('dato',
        'Entran menos dólares, el cambio sigue quieto y las reservas se van gastando. En 2008 alcanzaban para pagar casi catorce meses de importaciones. En 2023, para un mes y medio.',
        grafico=graf('lineas', '¿Para cuántos meses de compras alcanzan?', MESES(2005, 2024), 'dólares,', destacar={'pais': B, 'anio': 2023, 'texto': '2023: un mes y medio'}, formato={'decimales': 1}),
        cifras=[cifra('casi catorce meses', 13.9, MESES(2005, 2024), 'valor', pais=B, anio=2008),
                cifra('para un mes y medio', 1.5, MESES(2005, 2024), 'valor', pais=B, anio=2023)],
        sellos=[{'texto': '1,5 MESES', 'pais': B, 'animo': 'triste', 'dice': 'mes'}]),
    esc('giro',
        'Ojo con un matiz. Mientras hubo reservas, la moneda fija sí dio precios más quietos que en Perú. Entre 2015 y 2024, la inflación de Bolivia promedió 2,6 % al año. La de Perú, 3,7 %. En 2022, Bolivia marcó 1,7 % y Perú más de 8 %.',
        grafico=graf('lineas', 'Precios al consumidor, 2015–2024', IPC(2015, 2024), 'matiz.', destacar={'pais': B, 'anio': 2022, 'texto': '2022'}, formato=PCT),
        cifras=[cifra('promedió 2,6 % al año', 2.57, IPC(2015, 2024), 'promedio', pais=B),
                cifra('La de Perú, 3,7 %', 3.68, IPC(2015, 2024), 'promedio', pais=P),
                cifra('Bolivia marcó 1,7 %', 1.7, IPC(2015, 2024), 'valor', pais=B, anio=2022),
                cifra('Perú más de 8 %', 8.3, IPC(2015, 2024), 'valor', pais=P, anio=2022)],
        rotulo={'texto': '2,6 % CONTRA 3,7 %', 'dice': 'promedió'}),
    esc('relato',
        'Desde 2023 los dólares escasean. Los bancos limitan cuánto se puede sacar o enviar afuera, aparece un precio paralelo y en varias ciudades hay filas para cargar diésel.',
        visual=iconos([('🏧', 'Dólares racionados', 'limitan', 'no'), ('💱', 'Un precio paralelo', 'paralelo'), ('⛽', 'Filas por diésel', 'diésel.')], titulo='Bolivia, desde 2023')),
    esc('dato',
        'Y los precios se sueltan. El Instituto Nacional de Estadística de Bolivia informó el 6 de enero de 2026 que los precios al consumidor subieron un 20,4 % durante 2025. Medida como promedio del año, casi un 20 %. En Perú, ese año, fue de 1,5 %.',
        fuenteEnVoz=True,
        grafico=graf('lineas', 'Precios al consumidor, 2015–2025', IPC(2015, 2025), 'sueltan.', destacar={'pais': B, 'anio': 2025, 'texto': '2025'}, formato=PCT),
        cifras=[cifra('subieron un 20,4 %', 20.4, IPC_INE, 'valor', pais=B, anio=2025),
                cifra('casi un 20 %', 19.5, IPC(2015, 2025), 'valor', pais=B, anio=2025),
                cifra('fue de 1,5 %', 1.53, IPC(2015, 2025), 'valor', pais=P, anio=2025)],
        sellos=[{'texto': '20,4 %', 'pais': B, 'animo': 'triste', 'dice': 'subieron'}]),
    esc('dato',
        'La producción también se resiente. En 2024 y 2025, lo que produce cada boliviano cae dos años seguidos: un 2,5 % y casi un 3 %. Frente a 2019, ya es un 8 % menos.',
        grafico=graf('barras', 'Bolivia: producción por persona, % anual', CREC(2015, 2025), 'producción', destacar={'pais': B, 'anio': 2025}, formato=PCT),
        cifras=[cifra('un 2,5 %', -2.5, CREC(2015, 2025), 'valor', pais=B, anio=2024),
                cifra('casi un 3 %', -2.9, CREC(2015, 2025), 'valor', pais=B, anio=2025),
                cifra('un 8 % menos', -7.8, KD(2019, 2025, (B,)), 'variacion', pais=B, anio=2019, anioB=2025)]),
    esc('dato',
        'Con su propia línea de pobreza, la que define cada país, Bolivia pasa de 38 % en 2024 a casi 45 % en 2025. Parte de lo que se ganó en el auge se está perdiendo.',
        grafico=graf('area', 'Bolivia: pobreza con su línea nacional', POBN(2016, 2025, (B,)), 'pobreza,', destacar={'pais': B, 'anio': 2025}, formato=PCT0),
        cifras=[cifra('de 38 %', 38.1, POBN(2016, 2025, (B,)), 'valor', pais=B, anio=2024),
                cifra('a casi 45 %', 44.7, POBN(2016, 2025, (B,)), 'valor', pais=B, anio=2025)]),
    esc('relato',
        'A fines de junio de 2026, el Banco Central de Bolivia deja el cambio fijo y pasa a uno flexible: el precio oficial del dólar se calcula cada día con lo que se transa en los bancos. Lo que haga ese cambio todavía no aparece en los datos anuales.',
        visual=foto('File:Banco Central de Bolivia, La Paz.jpg', 'Banco Central de Bolivia La Paz', alternativas=['Banco Central de Bolivia building', 'La Paz Bolivia central bank'], pie='Banco Central de Bolivia, La Paz'),
        rotulo={'texto': 'FIN DEL CAMBIO FIJO, 2026', 'dice': 'flexible:'}),
    esc('reenganche',
        'Con todo esto sobre la mesa, toca el marcador. Y no todas las categorías las gana el mismo país.'),
]}

# ------------------------------------------------------------------ capítulo 4
cap4 = {'titulo': 'Perú contra Bolivia: el marcador con datos', 'escenas': [
    esc('planteamiento',
        'Para el marcador uso datos del Banco Mundial, con la misma vara para los dos, desde 1990, cuando partían empatados. Miro producción, precios, colchón de dólares, inversión y pobreza.',
        fuenteEnVoz=True,
        visual=iconos([('🏭', 'Producción', 'producción,'), ('🛒', 'Precios', 'precios,'), ('💵', 'Colchón de dólares', 'colchón'), ('📈', 'Inversión', 'inversión'), ('🧺', 'Pobreza', 'pobreza.')], titulo='El marcador')),
    esc('dato',
        'Primero, producción por persona, corregida por precios. Las líneas se separan desde comienzos de los dos mil. En 2025, un peruano produce unos 16.100 dólares al año. Un boliviano, unos 11.000. Casi una vez y media.',
        grafico=graf('lineas', 'Producción por persona, 1990–2025', PPA(1990, 2025), 'producción', destacar={'pais': P}, formato=USD,
                     anotaciones=[(1990, '1990: empate', 'separan'), (2025, '2025: ×1,46', 'media.')]),
        visual=foto('File:Lima, Peru City -- Skyline (Miraflores).jpg', 'Lima Peru skyline Miraflores', alternativas=['Miraflores Skyline Lima Peru', 'Lima Peru coast skyline'], pie='Lima, Perú (2013)'),
        disposicion='dividido',
        cifras=[cifra('unos 16.100 dólares', 16079, PPA(1990, 2025), 'valor', pais=P, anio=2025),
                cifra('unos 11.000', 11000, PPA(1990, 2025), 'valor', pais=B, anio=2025),
                cifra('Casi una vez y media', 1.46, PPA(1990, 2025), 'razon', pais=P, paisB=B, anio=2025)],
        sellos=[{'texto': '×1,46', 'pais': P, 'animo': 'feliz', 'dice': 'Casi'}]),
    esc('dato',
        'En precios, sumando los veinte años desde el decreto, de 2006 a 2025, la inflación promedio de Bolivia da 5,2 % anual. La de Perú, 3,3 %.',
        grafico=graf('comparacion', 'Inflación promedio, 2006–2025', IPC(2006, 2025), 'precios,', destacar={'pais': P}, formato=PCT),
        cifras=[cifra('5,2 % anual', 5.2, IPC(2006, 2025), 'promedio', pais=B),
                cifra('Perú, 3,3 %', 3.28, IPC(2006, 2025), 'promedio', pais=P)]),
    esc('dato',
        'En colchón de dólares, la distancia es grande. En 2024, las reservas de Perú alcanzaban para pagar más de diez meses de importaciones. Las de Bolivia, para menos de dos.',
        grafico=graf('comparacion', '2024: meses de compras que cubren las reservas', MESES(2024, 2024, (P, B)), 'colchón', destacar={'pais': P}, formato={'decimales': 1}),
        cifras=[cifra('más de diez meses', 10.5, MESES(2024, 2024, (P, B)), 'valor', pais=P, anio=2024),
                cifra('para menos de dos', 1.8, MESES(2024, 2024, (P, B)), 'valor', pais=B, anio=2024)]),
    esc('dato',
        'La inversión de afuera cuenta algo parecido. Entre 2015 y 2024, la que entró a Perú promedió casi un 3 % de su economía cada año. La que entró a Bolivia, menos de medio punto.',
        grafico=graf('lineas', 'Inversión extranjera, 2015–2024', IED(2015, 2024), 'inversión', destacar={'pais': B}, formato=PCT),
        cifras=[cifra('casi un 3 %', 2.85, IED(2015, 2024), 'promedio', pais=P),
                cifra('menos de medio punto', 0.41, IED(2015, 2024), 'promedio', pais=B)]),
    esc('giro',
        'En pobreza, el marcador se da vuelta. Con la misma línea de 8,30 dólares al día, en 2024 era pobre el 17 % de los bolivianos y el 36 % de los peruanos. Desde 2006, el Gini de Bolivia cayó casi 16 puntos. El de Perú, unos 10.',
        grafico=graf('comparacion', '2024: pobreza con 8,30 dólares al día', POBR(2024, 2024), 'pobreza,', destacar={'pais': B}, formato=PCT),
        cifras=[cifra('el 17 %', 17.4, POBR(2024, 2024), 'valor', pais=B, anio=2024),
                cifra('el 36 %', 36.2, POBR(2024, 2024), 'valor', pais=P, anio=2024),
                cifra('cayó casi 16 puntos', -15.8, GINI(2006, 2024), 'diferencia', pais=B, anio=2006, anioB=2024),
                cifra('unos 10', -10.2, GINI(2006, 2024), 'diferencia', pais=P, anio=2006, anioB=2024)],
        sellos=[{'texto': '17 %', 'pais': B, 'animo': 'feliz', 'dice': 'vuelta.'}],
        mascota={'pose': 'sorpresa', 'bocadillo': '¿Menos pobreza en Bolivia?', 'dice': 'bolivianos'}),
    esc('dato',
        'Con producción tan distinta, no sé explicarlo del todo. Una parte puede estar en cómo cada encuesta mide precios e ingresos. Y Perú tampoco tiene la pobreza resuelta: con su propia línea, pasó de 20 % en 2019 a casi 26 % en 2025.',
        grafico=graf('area', 'Perú: pobreza con su línea nacional', POBN(2015, 2025, (P,)), 'producción', destacar={'pais': P, 'anio': 2025}, formato=PCT0),
        cifras=[cifra('de 20 %', 20.2, POBN(2015, 2025, (P,)), 'valor', pais=P, anio=2019),
                cifra('a casi 26 %', 25.7, POBN(2015, 2025, (P,)), 'valor', pais=P, anio=2025)]),
    esc('significado',
        'Lo que me llevo, para alguien en La Paz o en Lima. Perú ganó en producción, en reservas y en inversión, y tiene más colchón para un mal año. Bolivia, en su década de gas caro, bajó la desigualdad más que Perú y en 2024 medía menos pobreza con la misma línea. Lo difícil fue sostenerlo cuando el gas se abarató, con la moneda fija y las reservas gastándose. Los dos vivieron de lo que sacaban del suelo, cobre en un caso y gas en el otro. Lo que muestran los datos es quién llegó a 2025 con colchón.',
        visual=mapa([P, B], zoom=4.3, centro=CENTRO2, etiquetas=[LAPAZ, LIMA], viaje={'desde': B, 'hasta': P, 'dice': 'Lima.'}),
        rotulo={'texto': 'PRODUCCIÓN CONTRA REPARTO', 'dice': 'desigualdad'}),
    esc('reenganche', 'Queda un número.'),
]}

numero = {
    'texto': ('Es 87 %. Eso cayeron las reservas netas de Bolivia entre fines de 2014 y fines de 2024, según su Banco Central. '
              'En 2025 se recuperaron en parte, sobre todo porque subió el precio del oro que guarda. Las reservas totales de Perú, con la cuenta del Banco Mundial, crecieron un 27 % en esos diez años.'),
    'grafico': graf('barras', 'Reservas netas de Bolivia (millones de US$)', RIN, '87', destacar={'pais': B, 'anio': 2024}, formato={'prefijo': 'US$ ', 'decimales': 0},
                    anotaciones=[(2024, '2024: −87 %', '2024,'), (2025, '2025: sube el oro', 'oro')]),
    'cifras': [cifra('Es 87 %', -86.9, RIN, 'variacion', pais=B, anio=2014, anioB=2024),
               cifra('crecieron un 27 %', 26.7, RESP, 'variacion', pais=P, anio=2014, anioB=2024)],
}

props = {
    'id': ID,
    'cabecera': 'PERÚ Y BOLIVIA · 1990–2025',
    'gancho': gancho,
    'promesa': promesa,
    'promesaVisual': promesaVisual,
    'indice': ['Perú, 1990', 'Bolivia, 2006', 'Sin dólares', 'El marcador'],
    'estructura': 'comparacion',
    'capitulos': [cap1, cap2, cap3, cap4],
    'numeroQueNadieMira': numero,
    'remate': 'Perú ganó en producción y en reservas. Bolivia ganó en reparto, hasta que le faltaron los dólares.',
    'siguiente': 'Chile y Perú venden cobre al mismo mundo y comparten frontera. ¿Por qué a uno le rinde más que al otro?',
    'miniatura': {'texto': '¿QUIÉN GANÓ?'},
    'fuentes': [
        {'texto': 'Banco Mundial, WDI: PIB por persona en PPA (NY.GDP.PCAP.PP.KD) y en US$ de 2015 (NY.GDP.PCAP.KD), CC BY 4.0', 'url': 'https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.KD'},
        {'texto': 'Banco Mundial, WDI: inflación (FP.CPI.TOTL.ZG), reservas (FI.RES.TOTL.CD, FI.RES.TOTL.MO), tipo de cambio (PA.NUS.FCRF), CC BY 4.0', 'url': 'https://data.worldbank.org/indicator/FI.RES.TOTL.MO'},
        {'texto': 'Banco Mundial, WDI: pobreza (SI.POV.UMIC, SI.POV.NAHC), Gini (SI.POV.GINI), inversión extranjera, exportaciones y rentas de recursos, CC BY 4.0', 'url': 'https://data.worldbank.org/indicator/SI.POV.UMIC'},
        {'texto': 'Banco Central de Bolivia, CP 5/2026 (5-II-2026): RIN al cierre de 2025 y 2024', 'url': URL_BCB},
        {'texto': 'Banco Central de Bolivia, Administración de las RIN 2014: RIN al 31-XII-2014', 'url': 'https://www.bcb.gob.bo/webdocs/files_noticias/Adm_RIN%202014.pdf'},
        {'texto': 'INE Bolivia (6-I-2026): IPC, variación acumulada de 2025', 'url': URL_INE},
        {'texto': 'Banco Central de Bolivia, RD 88/2026 (26-VI-2026) y NP 15/2026 (30-VII-2026): régimen cambiario flexible', 'url': 'https://www.bcb.gob.bo/webdocs/files_noticias/NP15-30%20JULIO.pdf'},
        {'texto': 'Decreto Supremo 28701 (1-V-2006), nacionalización de los hidrocarburos', 'url': 'https://www.lexivox.org/norms/BO-DS-28701.html'},
        {'texto': 'Perú, Decreto Supremo 021-2000-EM: contrato de licencia del Lote 88 (Camisea), Pluspetrol como operador', 'url': 'https://cdn.www.gob.pe/uploads/document/file/5981364/5137543-decreto-supremo-n-021-2000-em.pdf'},
        {'texto': 'Perú, Decreto Supremo 107-2004-EF: explotación comercial del gas de Camisea desde agosto de 2004', 'url': 'https://www.mef.gob.pe/es/por-instrumento/decreto-supremo/1228-d-s-n-107-2004-ef/file'},
        {'texto': 'Perú, Decreto de Urgencia 007-2025 (El Peruano, 28-VI-2025): bienes del ex Gasoducto Sur Peruano; contrato del 23-VII-2014, terminado por RS 004-2017-EM', 'url': 'https://busquedas.elperuano.pe/dispositivo/NL/2414183-1'},
    ],
}

descripcion = '''¿Le fue mejor a Bolivia, que nacionalizó el gas en 2006, o a Perú, que abrió su economía en 1990 y no lo nacionalizó? Antes, Ecuador contra Perú: https://youtu.be/hRv0THGMPk4

Del decreto del 1 de mayo de 2006 en La Paz al fujishock de agosto de 1990 en Lima, y treinta y cinco años de datos del Banco Mundial con la misma vara para los dos. En 1990, un peruano y un boliviano producían prácticamente lo mismo por persona; en 2025, el peruano produce casi una vez y media.
El marcador no es parejo: Perú gana en producción, reservas e inversión; Bolivia redujo más la desigualdad y en 2024 medía menos pobreza con la línea de 8,30 dólares al día. Entre fines de 2014 y fines de 2024, las reservas netas de Bolivia cayeron un 87 %, según su Banco Central.

Fuentes:
- Banco Mundial, WDI (CC BY 4.0): NY.GDP.PCAP.PP.KD, NY.GDP.PCAP.KD, NY.GDP.PCAP.KD.ZG, FP.CPI.TOTL.ZG, FI.RES.TOTL.CD, FI.RES.TOTL.MO, PA.NUS.FCRF, SI.POV.UMIC, SI.POV.NAHC, SI.POV.GINI, BX.KLT.DINV.WD.GD.ZS, NE.EXP.GNFS.ZS, NY.GDP.TOTL.RT.ZS, SP.POP.TOTL https://data.worldbank.org
- Banco Central de Bolivia: CP 5/2026 (RIN 2024 y 2025), Administración de las RIN 2014, RD 88/2026 y NP 15/2026 (régimen cambiario) https://www.bcb.gob.bo
- INE Bolivia: IPC diciembre de 2025 (6-I-2026) https://www.ine.gob.bo
- Decreto Supremo 28701 (1-V-2006).

Voz sintetizada. Guion, gráficos y montaje propios a partir de datos abiertos; fotos de Wikimedia Commons con su crédito abajo.
No es asesoría financiera: el video describe lo que muestran los datos.'''

guion = {'plantilla': 'tesis', 'id': ID, 'titulo': 'Bolivia nacionalizó el gas y Perú no. ¿Quién ganó?', 'descripcion': descripcion,
         'hashtags': ['#peru', '#bolivia', '#economia', '#nacionalizacion', '#datos'], 'props': props}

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

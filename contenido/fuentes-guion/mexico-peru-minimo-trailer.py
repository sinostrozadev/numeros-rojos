#!/usr/bin/env python3
"""Tráiler Short del largo México–Perú (sueldo mínimo).
   python3 contenido/fuentes-guion/mexico-peru-minimo-trailer.py > contenido/guiones/2026-12-18-grafico-mexico-peru-minimo-trailer.json"""
import json, sys, os, io, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('largo', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mexico-peru-minimo.py'))
with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)
M, P, REAL, POBR, cifra, graf, esc = L.M, L.P, L.REAL, L.POBR, L.cifra, L.graf, L.esc
ID = 'pendiente-grafico-mexico-peru-minimo-trailer'
POB = POBR(2014, 2024)
props = {
    'id': ID,
    'gancho': {
        'texto': 'Desde 2018, México duplicó su sueldo mínimo. Perú lo dejó cuatro años quieto.',
        'rotulo': 'MÉXICO LO DUPLICÓ',
    },
    'grafico': graf('lineas', '¿Cuánto rinde el sueldo mínimo? (2018 = 100)', REAL, 'Desde', destacar={'pais': M, 'anio': 2025}, formato={'decimales': 0},
                    anotaciones=[(2025, 'México ×2,25'), (2024, 'Perú, bajo 2018')]),
    'escenas': [
        esc('dato', 'Con la inflación descontada, y datos del Banco Mundial, el mínimo mexicano de 2025 rinde dos veces y cuarto lo de 2018. El peruano, un poco menos que en 2018.',
            fuenteEnVoz=True, usaGraficoPrincipal=True,
            cifras=[cifra('dos veces y cuarto', 225.1, REAL, 'valor', pais=M, anio=2025),
                    cifra('un poco menos', 93.5, REAL, 'valor', pais=P, anio=2025)],
            rotulo={'texto': 'MÉXICO ×2,25', 'dice': 'cuarto'}),
        esc('giro', 'Y la pobreza: en 2018 empataban en 35 %. En 2024, México 21 % y Perú 36 %.',
            grafico=graf('lineas', 'Pobreza con 8,30 dólares al día', POB, 'pobreza:', destacar={'pais': M, 'anio': 2024}, formato={'sufijo': ' %', 'decimales': 0}),
            cifras=[cifra('empataban en 35 %', 35.3, POB, 'valor', pais=M, anio=2018),
                    cifra('México 21 %', 21.4, POB, 'valor', pais=M, anio=2024),
                    cifra('Perú 36 %', 36.2, POB, 'valor', pais=P, anio=2024)],
            rotulo={'texto': '21 % CONTRA 36 %', 'dice': '36'}),
    ],
    'remate': '¿Fue el sueldo, o fue otra cosa? Lo explico en el video largo de hoy.',
    'fuentes': [
        {'texto': 'CONASAMI: salario mínimo general 2018–2027', 'url': L.URL_CONASAMI},
        {'texto': 'MTPE: remuneración mínima vital (DS 015-2026-TR)', 'url': L.URL_MTPE},
        {'texto': 'Banco Mundial, WDI: IPC (FP.CPI.TOTL) y pobreza (SI.POV.UMIC), CC BY 4.0', 'url': 'https://data.worldbank.org/indicator/SI.POV.UMIC'},
    ],
    'enlaceLargo': 'pendiente-tesis-mexico-peru-minimo',
}
descripcion = '''Video completo: hoy en el canal, a las 17:00 de Lima, 16:00 de Ciudad de México (19:00 en Chile).

¿Le fue mejor a México, que desde 2019 subió su sueldo mínimo cada año, o a Perú, que lo dejó en 930 soles de 2018 a 2022?
Descontada la inflación, el mínimo mexicano de 2025 rinde dos veces y cuarto lo de 2018; el peruano, que subió dos veces en soles, rinde un poco menos que en 2018. En pobreza partían empatados. Este Short deja la pregunta abierta: el marcador completo, con empleo, precios y consumo, está en el video largo.

Fuentes:
- CONASAMI (gob.mx): salario mínimo general. MTPE (gob.pe): remuneración mínima vital.
- Banco Mundial, WDI (CC BY 4.0): FP.CPI.TOTL, SI.POV.UMIC https://data.worldbank.org
- Poder de compra: cálculo propio con esos datos.

Voz sintetizada. Gráficos generados a partir de datos abiertos.
No es asesoría financiera: el video describe lo que muestran los datos.'''
guion = {'plantilla': 'grafico', 'id': ID, 'titulo': 'México duplicó su sueldo mínimo. ¿Y Perú? ¿Quién ganó?', 'descripcion': descripcion,
         'hashtags': ['#shorts', '#peru', '#mexico', '#sueldominimo', '#economia'], 'props': props}
for e in props['escenas']:
    for cf in e.get('cifras', []):
        if cf['texto'] not in e['texto']: print('CIFRA NO LITERAL', cf['texto'], file=sys.stderr)
print(json.dumps(guion, ensure_ascii=False, indent=1))

# -*- coding: utf-8 -*-
{
    'name': "Gestionar liga de fútbol",
    'summary': "Gestionar una liga de fútbol",
    'description': "Gestión de una liga de fútbol",
    'application': True,
    'author': "Adriano",
    'website': "https://www.staytuned.com.es",
    'category': 'Tools',
    'version': '1.0',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/liga_equipo.xml',                        # --- Vista de equipos ---
        'views/liga_equipo_clasificacion.xml',          # --- Vista de clasificación ---
        'report/liga_equipo_clasificacion_report.xml',  # --- Informe de clasificación ---
        'report/liga_partido_report.xml',               # --- Informe de partidos ---
        'views/liga_partido.xml',                       # --- Vista de partidos ---
        'wizard/liga_equipo_wizard.xml',                # --- Wizard para introducir equipos ---
        'wizard/liga_partido_wizard.xml',               # --- Wizard para crear partidos ---
    ],
}
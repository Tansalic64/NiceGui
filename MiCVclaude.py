#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CV Profesional - Diseño Dos Columnas con NiceGUI
=================================================

Columna izquierda (estrecha, oscura): datos personales, contacto,
                                      habilidades, idiomas, formación.
Columna derecha (ancha, clara):       perfil, experiencia profesional.

Requisitos:
    pip install nicegui

Uso:
    python3 cv_twocolumn.py

La aplicación se ejecutará en: http://localhost:8080
"""

import os
from nicegui import ui

# ==================== DATOS DEL CV ====================

CV = {
    "nombre":    "Pedro Antonio",
    "apellidos": "Cabaleiro González",
    "titulo":    "Especialista en Sistemas de Información\nDesarrollador Senior de Aplicaciones",
    "ubicacion": "Tomiño, Pontevedra — España",
    "email":     "pedrocabaleiro64@gmail.com",
    "telefono":  "+34 677 316 531",
    "transporte":"Vehículo propio",
    "nacimiento":"29 de junio de 1964  ·  Villingen, Alemania",
    "situacion": "Disponible · Búsqueda activa",

    "perfil": (
        "Profesional con más de 32 años de experiencia consolidada en el sector tecnológico. "
        "Especialista en sistemas de información empresariales, desarrollo de aplicaciones ERP "
        "y migración de plataformas. Amplia trayectoria en mantenimiento, evolución y creación "
        "de sistemas críticos en entornos mainframe, consola y gráficos. "
        "Reconocido por la continuidad, fiabilidad y la capacidad de adaptación a nuevas "
        "tecnologías manteniendo la estabilidad operativa."
    ),

    "skills": [
        ("Sistemas Operativos", "Linux · Windows Server · UNIX · AS/400 · Theos"),
        ("Lenguajes",           "COBOL · RPG · RMCOBOL · Visual Velázquez · Python · Bash · SQL"),
        ("Bases de Datos",      "MySQL · RMCOBOL · S36 · AS/400"),
        ("ERP & Dominios",      "Farmatic · Pesquero · Logística · Comunidades de Aguas"),
        ("Arquitectura",        "Migración consola→gráfico · Aplicaciones multiplataforma"),
        ("Transversal",         "Análisis de requisitos · Formación · Alta disponibilidad"),
    ],

    "idiomas": [
        ("Alemán",  "C2 — Lengua materna",   "🇩🇪"),
        ("Español", "C2 — Nativo",            "🇪🇸"),
        ("Inglés",  "B1/B2 — Técnico-Medio",  "🇬🇧"),
    ],

    "formacion": [
        ("Certificado Técnico",      "Programación de Sistemas Informáticos"),
        ("FP II",                    "Informática de Gestión"),
        ("E.O. de Idiomas",          "Alemán — tres primeros grados"),
        ("Bachillerato",             "Educación Secundaria Superior"),
    ],

    "info_laboral": [
        ("Antigüedad total",   "32 años, 9 meses"),
        ("Días cotizados",     "11.975 días"),
        ("Situación actual",   "Disponible — En búsqueda activa"),
    ],

    "experiencia": [
        {
            "empresa":  "PESCAPUERTA SA",
            "cargo":    "Especialista en Sistemas de Información · Desarrollador Senior",
            "periodo":  "Agosto 2001 — Marzo 2025",
            "duracion": "23 años 7 meses",
            "color":    "#1B4F72",
            "logros": [
                "Migración completa del ERP de consola a entorno gráfico (Linux, Windows Server, RMCOBOL, Visual Velázquez).",
                "Mantenimiento y evolución de sistemas críticos empresariales con alta disponibilidad.",
                "Diseño e implementación de nuevos procesos y servicios dentro del ERP.",
                "Desarrollo del proyecto de Notas de Pesca para gestión integral de la flota pesquera.",
                "23 años de continuidad en una empresa de referencia del sector pesquero gallego.",
            ],
        },
        {
            "empresa":  "FRIGORÍFICOS PUERTA PRADO, S.A.",
            "cargo":    "Técnico de Sistemas · Analista de ERP",
            "periodo":  "Marzo 1999 — Julio 2001",
            "duracion": "2 años 4 meses",
            "color":    "#1A5276",
            "logros": [
                "Mantenimiento ERP en entornos heterogéneos (UNIX, Windows, RMCOBOL).",
                "Adaptación de sistemas para el cambio de milenio Y2K sin incidencias.",
                "Migración para la compatibilidad con el Euro (€) dentro del plazo reglamentario.",
                "Creación de nuevos procesos de gestión en RMCOBOL.",
            ],
        },
        {
            "empresa":  "ACCENTURE OUTSOURCING SERVICES",
            "cargo":    "Técnico de Outsourcing IT · Especialista Mainframe",
            "periodo":  "Mayo 1995 — Noviembre 1996",
            "duracion": "1 año 6 meses",
            "color":    "#154360",
            "logros": [
                "Outsourcing del Departamento IT de Pescanova — referente gallego en outsourcing mainframe.",
                "Mantenimiento del ERP corporativo en mainframe S36 y AS/400 (COBOL, RPG).",
                "Gestión de sistemas críticos de gran escala con requisitos de alta disponibilidad.",
            ],
        },
        {
            "empresa":  "SYSTEM CLASS, S.L.",
            "cargo":    "Técnico Informático · Especialista Soluciones Farmacéuticas",
            "periodo":  "Noviembre 1991 — Mayo 1995",
            "duracion": "3 años 6 meses",
            "color":    "#0E3047",
            "logros": [
                "Mantenimiento de equipos y sistemas bajo S.O. Theos.",
                "Implantación y mantenimiento del ERP farmacéutico Farmatic.",
                "Montaje de sistemas informáticos en redes de farmacias gallegas.",
                "Formación presencial a farmacéuticos y auxiliares de farmacia.",
            ],
        },
    ],
}

# ==================== ESTILOS CSS ====================

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Source+Sans+3:wght@300;400;600&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

body {
    background: #e8e4dc;
    font-family: 'Source Sans 3', sans-serif;
    font-weight: 400;
    color: #1a1a1a;
    min-height: 100vh;
}

/* ── CONTENEDOR PRINCIPAL ── */
.cv-wrap {
    display: flex;
    min-height: 100vh;
    max-width: 1200px;
    margin: 0 auto;
    box-shadow: 0 0 60px rgba(0,0,0,0.25);
}

/* ── COLUMNA IZQUIERDA ── */
.col-left {
    width: 300px;
    min-width: 300px;
    background: #0D1F2D;
    color: #d4cfc8;
    padding: 0;
    display: flex;
    flex-direction: column;
}

.left-header {
    background: #0a1820;
    padding: 40px 28px 32px;
    border-bottom: 3px solid #C5973A;
}

.left-header .nombre {
    font-family: 'Playfair Display', serif;
    font-size: 1.55rem;
    font-weight: 700;
    color: #ffffff;
    line-height: 1.25;
    letter-spacing: 0.03em;
}

.left-header .apellidos {
    font-family: 'Playfair Display', serif;
    font-size: 1.1rem;
    font-weight: 600;
    color: #C5973A;
    margin-top: 4px;
    letter-spacing: 0.04em;
}

.left-header .titulo-left {
    font-size: 0.78rem;
    color: #8a9baa;
    margin-top: 14px;
    line-height: 1.5;
    font-weight: 300;
    letter-spacing: 0.03em;
    text-transform: uppercase;
    white-space: pre-line;
}

.left-section {
    padding: 24px 28px;
    border-bottom: 1px solid #1e3347;
}

.left-section-title {
    font-size: 0.7rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.18em;
    color: #C5973A;
    margin-bottom: 14px;
}

/* Contacto */
.contact-row {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    margin-bottom: 10px;
    font-size: 0.82rem;
    color: #b0bec5;
    line-height: 1.4;
}

.contact-icon {
    color: #C5973A;
    font-size: 0.85rem;
    margin-top: 1px;
    min-width: 16px;
    text-align: center;
}

/* Skills */
.skill-row {
    margin-bottom: 13px;
}

.skill-label {
    font-size: 0.72rem;
    font-weight: 600;
    color: #7fa8c4;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 4px;
}

.skill-value {
    font-size: 0.82rem;
    color: #c0cdd6;
    line-height: 1.5;
}

/* Idiomas */
.lang-row {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 10px;
}

.lang-flag { font-size: 1.1rem; }

.lang-name {
    font-size: 0.85rem;
    font-weight: 600;
    color: #d4cfc8;
}

.lang-level {
    font-size: 0.75rem;
    color: #7fa8c4;
}

/* Formación */
.form-row {
    margin-bottom: 11px;
}

.form-title {
    font-size: 0.82rem;
    font-weight: 600;
    color: #c5d3dc;
}

.form-desc {
    font-size: 0.76rem;
    color: #7a9bb0;
    margin-top: 2px;
}

/* Info laboral */
.info-row {
    margin-bottom: 9px;
}

.info-lbl {
    font-size: 0.7rem;
    font-weight: 600;
    color: #7fa8c4;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

.info-val {
    font-size: 0.82rem;
    color: #c0cdd6;
    margin-top: 2px;
}

/* ── COLUMNA DERECHA ── */
.col-right {
    flex: 1;
    background: #faf8f4;
    padding: 0;
    overflow-y: auto;
}

.right-top-bar {
    background: #1B4F72;
    padding: 18px 48px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.right-top-bar .anos {
    font-size: 0.78rem;
    color: #adc8dc;
    letter-spacing: 0.1em;
    text-transform: uppercase;
}

.right-top-bar .badge {
    background: #C5973A;
    color: #0D1F2D;
    font-size: 0.72rem;
    font-weight: 700;
    padding: 5px 14px;
    border-radius: 20px;
    letter-spacing: 0.1em;
    text-transform: uppercase;
}

.right-body {
    padding: 44px 48px;
}

/* Perfil */
.section-heading {
    font-family: 'Playfair Display', serif;
    font-size: 1.25rem;
    color: #0D1F2D;
    font-weight: 700;
    letter-spacing: 0.02em;
    margin-bottom: 6px;
    padding-bottom: 8px;
    border-bottom: 2px solid #C5973A;
}

.perfil-txt {
    font-size: 0.92rem;
    color: #444;
    line-height: 1.8;
    margin-bottom: 40px;
}

/* Experiencia */
.exp-block {
    margin-bottom: 36px;
    padding-left: 20px;
    position: relative;
}

.exp-block::before {
    content: '';
    position: absolute;
    left: 0;
    top: 6px;
    bottom: -20px;
    width: 3px;
    background: linear-gradient(to bottom, var(--exp-color, #1B4F72), transparent);
}

.exp-dot {
    position: absolute;
    left: -5px;
    top: 5px;
    width: 13px;
    height: 13px;
    border-radius: 50%;
    background: var(--exp-color, #1B4F72);
    border: 2px solid #faf8f4;
    box-shadow: 0 0 0 2px var(--exp-color, #1B4F72);
}

.exp-empresa {
    font-family: 'Playfair Display', serif;
    font-size: 1.05rem;
    font-weight: 700;
    color: #0D1F2D;
    margin-bottom: 2px;
}

.exp-cargo {
    font-size: 0.82rem;
    color: #1B4F72;
    font-weight: 600;
    margin-bottom: 4px;
    letter-spacing: 0.02em;
}

.exp-meta {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 12px;
}

.exp-periodo {
    font-size: 0.76rem;
    color: #888;
}

.exp-duracion {
    font-size: 0.72rem;
    font-weight: 700;
    color: #faf8f4;
    background: var(--exp-color, #1B4F72);
    padding: 3px 10px;
    border-radius: 12px;
    letter-spacing: 0.06em;
}

.exp-logros {
    list-style: none;
    padding: 0;
}

.exp-logros li {
    font-size: 0.85rem;
    color: #3a3a3a;
    line-height: 1.65;
    padding: 4px 0 4px 20px;
    position: relative;
}

.exp-logros li::before {
    content: '▸';
    position: absolute;
    left: 0;
    color: #C5973A;
    font-size: 0.85rem;
}

/* Footer derecho */
.right-footer {
    margin-top: 20px;
    padding-top: 20px;
    border-top: 1px solid #ddd;
    font-size: 0.78rem;
    color: #aaa;
    text-align: right;
}

/* Print */
@media print {
    body { background: white; }
    .cv-wrap { box-shadow: none; max-width: 100%; }
    .col-left { print-color-adjust: exact; -webkit-print-color-adjust: exact; }
}
"""

# ==================== CONSTRUCCIÓN DE LA UI ====================

def build_left(col):
    """Rellena la columna izquierda."""
    with col:
        # — Cabecera —
        ui.html(f"""
        <div class="left-header">
            <div class="nombre">{CV['nombre']}</div>
            <div class="apellidos">{CV['apellidos']}</div>
            <div class="titulo-left">{CV['titulo']}</div>
        </div>
        """)

        # — Contacto —
        contacto_html = """<div class="left-section">
            <div class="left-section-title">Contacto</div>"""
        items = [
            ("📍", CV["ubicacion"]),
            ("✉️", f'<a href="mailto:{CV["email"]}" style="color:#b0bec5;text-decoration:none">{CV["email"]}</a>'),
            ("📱", CV["telefono"]),
            ("🚗", CV["transporte"]),
            ("🎂", CV["nacimiento"]),
        ]
        for icon, val in items:
            contacto_html += f"""
            <div class="contact-row">
                <span class="contact-icon">{icon}</span>
                <span>{val}</span>
            </div>"""
        contacto_html += "</div>"
        ui.html(contacto_html)

        # — Habilidades técnicas —
        skills_html = """<div class="left-section">
            <div class="left-section-title">Competencias Técnicas</div>"""
        for label, vals in CV["skills"]:
            skills_html += f"""
            <div class="skill-row">
                <div class="skill-label">{label}</div>
                <div class="skill-value">{vals}</div>
            </div>"""
        skills_html += "</div>"
        ui.html(skills_html)

        # — Idiomas —
        lang_html = """<div class="left-section">
            <div class="left-section-title">Idiomas</div>"""
        for nombre, nivel, flag in CV["idiomas"]:
            lang_html += f"""
            <div class="lang-row">
                <span class="lang-flag">{flag}</span>
                <div>
                    <div class="lang-name">{nombre}</div>
                    <div class="lang-level">{nivel}</div>
                </div>
            </div>"""
        lang_html += "</div>"
        ui.html(lang_html)

        # — Formación —
        form_html = """<div class="left-section">
            <div class="left-section-title">Formación</div>"""
        for titulo, desc in CV["formacion"]:
            form_html += f"""
            <div class="form-row">
                <div class="form-title">{titulo}</div>
                <div class="form-desc">{desc}</div>
            </div>"""
        form_html += "</div>"
        ui.html(form_html)

        # — Información laboral —
        info_html = """<div class="left-section">
            <div class="left-section-title">Información Laboral</div>"""
        for lbl, val in CV["info_laboral"]:
            info_html += f"""
            <div class="info-row">
                <div class="info-lbl">{lbl}</div>
                <div class="info-val">{val}</div>
            </div>"""
        info_html += "</div>"
        ui.html(info_html)


def build_right(col):
    """Rellena la columna derecha."""
    with col:
        # — Barra superior —
        ui.html(f"""
        <div class="right-top-bar">
            <span class="anos">+32 años de experiencia en tecnología</span>
            <span class="badge">{CV['situacion']}</span>
        </div>
        """)

        with ui.element('div').classes('right-body'):

            # Perfil
            ui.html('<div class="section-heading">Perfil Profesional</div>')
            ui.html(f'<p class="perfil-txt">{CV["perfil"]}</p>')

            # Experiencia
            ui.html('<div class="section-heading">Experiencia Profesional</div>')
            ui.html('<div style="margin-top:24px"></div>')

            for exp in CV["experiencia"]:
                logros_li = "".join(f"<li>{l}</li>" for l in exp["logros"])
                ui.html(f"""
                <div class="exp-block" style="--exp-color:{exp['color']}">
                    <div class="exp-dot"></div>
                    <div class="exp-empresa">{exp['empresa']}</div>
                    <div class="exp-cargo">{exp['cargo']}</div>
                    <div class="exp-meta">
                        <span class="exp-periodo">{exp['periodo']}</span>
                        <span class="exp-duracion">{exp['duracion']}</span>
                    </div>
                    <ul class="exp-logros">{logros_li}</ul>
                </div>
                """)

            # Footer
            ui.html("""
            <div class="right-footer">
                Documento generado en Abril 2026 &nbsp;·&nbsp;
                Referencia: Vida Laboral certificada por la Seguridad Social &nbsp;·&nbsp;
                Disponible para entrevistas
            </div>
            """)


def main():
    ui.add_head_html(f'<style>{CSS}</style>')
    ui.add_head_html('<meta name="viewport" content="width=device-width, initial-scale=1">')

    # Contenedor raíz
    with ui.element('div').classes('cv-wrap'):
        left  = ui.element('div').classes('col-left')
        right = ui.element('div').classes('col-right')

    build_left(left)
    build_right(right)


# ==================== EJECUCIÓN ====================

if __name__ in {"__main__", "__mp_main__"}:
    main()
    port = int(os.environ.get("PORT", 8080))
    print("\n" + "="*55)
    print("  CV DOS COLUMNAS — NICEGUI")
    print("="*55)
    print(f"  ✓ URL: http://localhost:{port}")
    print("  ✓ Imprimir a PDF: Ctrl+P / Cmd+P")
    print("="*55 + "\n")
    ui.run(host="0.0.0.0", port=port, reload=False,
           title="CV — Pedro Antonio Cabaleiro González")
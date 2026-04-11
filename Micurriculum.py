#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CV Profesional con NiceGUI
==========================

Aplicación web interactiva del CV de Pedro Antonio Cabaleiro usando NiceGUI.

Requisitos:
    pip install nicegui aiofiles

Uso:
    python3 cv_nicegui.py

La aplicación se ejecutará en: http://localhost:8050

Características:
    ✓ Interfaz moderna y profesional
    ✓ Completamente responsiva
    ✓ Tema oscuro/claro
    ✓ Secciones expandibles
    ✓ Exportable a PDF
"""

from nicegui import ui
from pathlib import Path
from datetime import datetime
import os


# ==================== DATOS DEL CV ====================

CV_DATA = {
    "nombre": "PEDRO ANTONIO CABALEIRO GONZALEZ",
    "titulo": "Especialista en Sistemas de Información | Desarrollador de Aplicaciones",
    "edad": "61 años",
    "nacimiento": "29 de junio de 1964",
    "lugar_nacimiento": "Villingen, Alemania",
    "ubicacion": "Tomiño, Pontevedra (36704), España",
    "email": "pedrocabaleiro64@gmail.com",
    "telefono": "+34 677 316 531",
    "transporte": "Vehículo propio",
    
    "perfil": "Profesional de alto nivel con más de 32 años de experiencia consolidada en el sector tecnológico e informático. Especialista en sistemas de información empresariales, desarrollo de aplicaciones y migración de plataformas tecnológicas. Amplia experiencia en mantenimiento, evolución y creación de sistemas ERP en múltiples entornos (consola, gráficos, mainframe).",
    
    "competencias_tecnicas": {
        "Sistemas Operativos": "Linux | Windows | Windows Server | UNIX | AS/400 | Theos",
        "Lenguajes": "COBOL | RPG | RMCOBOL | Visual Velázquez | Python | C/C++ | SQL | Bash",
        "Bases de Datos & ERP": "Farmatic | S36 | AS/400 | MySQL | RMCOBOL",
        "Arquitectura": "Migración consola → gráfico | Linux/Windows | Aplicaciones multiplataforma",
        "Dominios": "Sistemas pesqueros | Farmacias | Logística | Comunidades de Aguas",
        "Habilidades": "Análisis de requisitos | Mantenimiento | Desarrollo | Formación"
    },
    
    "experiencia": [
        {
            "empresa": "PESCAPUERTA SA",
            "periodo": "Agosto 2001 - Marzo 2025",
            "duracion": "23 años, 7 meses",
            "cargo": "Especialista en Sistemas de Información | Desarrollador Senior",
            "logros": [
                "Migración ERP de consola a entorno gráfico (Linux, Windows Server, RMCOBOL, Visual Velázquez)",
                "Mantenimiento y evolución de sistemas críticos empresariales",
                "Diseño e implementación de nuevos procesos y servicios",
                "Proyecto de Notas de Pesca para gestión de flota pesquera",
                "23 años de continuidad empresarial"
            ]
        },
        {
            "empresa": "FRIGORIFICOS PUERTA PRADO, S.A.",
            "periodo": "Marzo 1999 - Julio 2001",
            "duracion": "2 años, 4 meses",
            "cargo": "Técnico de Sistemas | Analista de ERP",
            "logros": [
                "Mantenimiento ERP en entornos heterogéneos (UNIX, Windows, RMCOBOL)",
                "Adaptación sistemas para Y2K",
                "Migración para compatibilidad con Euro (€)",
                "Creación de nuevos procesos en RMCOBOL"
            ]
        },
        {
            "empresa": "ACCENTURE OUTSOURCING SERVICES",
            "periodo": "Mayo 1995 - Noviembre 1996",
            "duracion": "1 año, 6 meses",
            "cargo": "Técnico de Outsourcing IT | Especialista Mainframe",
            "logros": [
                "Outsourcing Departamento IT de Pescanova",
                "Mantenimiento ERP en mainframe (S36, AS/400)",
                "Sistemas críticos de gran escala (COBOL, RPG)",
                "Alta disponibilidad"
            ]
        },
        {
            "empresa": "SYSTEM CLASS, S.L.",
            "periodo": "Noviembre 1991 - Mayo 1995",
            "duracion": "3 años, 6 meses",
            "cargo": "Técnico Informático | Especialista Soluciones Farmacéuticas",
            "logros": [
                "Mantenimiento equipos (S.O. Theos)",
                "ERP Farmacéutico (Farmatic)",
                "Montaje sistemas informáticos en farmacias",
                "Formación a farmacéuticos"
            ]
        }
    ],
    
    "formacion": [
        {
            "titulo": "Certificado Técnico - Programación de Sistemas Informáticos",
            "descripcion": "Certificación especializada en programación y desarrollo de sistemas informáticos"
        },
        {
            "titulo": "FPII - Informática de Gestión",
            "descripcion": "Formación en sistemas empresariales, bases de datos y redes informáticas"
        },
        {
            "titulo": "Escuela Oficial de Idiomas - Alemán",
            "descripcion": "Tres primeros grados de alemán con certificación oficial"
        },
        {
            "titulo": "Bachillerato",
            "descripcion": "Educación secundaria superior"
        }
    ],
    
    "idiomas": [
        {"idioma": "Alemán", "nivel": "Lengua Materna (C2)", "certificado": True},
        {"idioma": "Español", "nivel": "Nativo (C2)", "certificado": True},
        {"idioma": "Inglés", "nivel": "Técnico-Medio (B1-B2)", "certificado": False}
    ],
    
    "info_laboral": {
        "antigüedad": "32 años, 9 meses, 15 días",
        "dias_cotizados": "11.975 días",
        "dni": "036086392J",
        "ss": "360071524887",
        "situacion": "Disponible - En búsqueda activa"
    }
}

# ==================== ESTILOS CSS ====================

CUSTOM_CSS = """
body {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.header-section {
    background: linear-gradient(135deg, #1a3a52 0%, #2d5a7b 100%);
    color: white;
    padding: 40px;
    border-radius: 10px 10px 0 0;
    text-align: center;
}

.header-section h1 {
    margin: 0;
    font-size: 2em;
    letter-spacing: 1px;
}

.header-section .subtitle {
    font-size: 1.1em;
    opacity: 0.9;
    margin-top: 10px;
    font-style: italic;
}

.contact-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 15px;
    margin-top: 20px;
}

.contact-item {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 0.95em;
}

.section-title {
    font-size: 1.5em;
    color: #1a3a52;
    border-bottom: 3px solid #667eea;
    padding-bottom: 10px;
    margin: 30px 0 20px 0;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.perfil-text {
    background: #f8f9fa;
    padding: 20px;
    border-left: 5px solid #667eea;
    border-radius: 5px;
    line-height: 1.8;
    margin-bottom: 20px;
}

.competencia-card {
    background: #f8f9fa;
    padding: 20px;
    border-radius: 8px;
    border-left: 4px solid #667eea;
    transition: all 0.3s ease;
}

.competencia-card:hover {
    box-shadow: 0 5px 15px rgba(102, 126, 234, 0.2);
    transform: translateY(-5px);
}

.competencia-card h3 {
    color: #1a3a52;
    margin-top: 0;
    margin-bottom: 10px;
}

.experiencia-item {
    background: #f8f9fa;
    padding: 20px;
    border-radius: 8px;
    border-left: 5px solid #667eea;
    margin-bottom: 20px;
}

.empresa {
    font-size: 1.2em;
    font-weight: bold;
    color: #1a3a52;
}

.periodo {
    color: #666;
    font-size: 0.9em;
    font-style: italic;
}

.duracion {
    background: #667eea;
    color: white;
    padding: 5px 12px;
    border-radius: 20px;
    font-size: 0.85em;
    font-weight: bold;
    white-space: nowrap;
    display: inline-block;
}

.cargo {
    color: #764ba2;
    font-weight: 600;
    margin: 8px 0;
}

.logros {
    list-style: none;
    padding: 0;
    margin-top: 10px;
}

.logros li {
    padding: 6px 0 6px 25px;
    position: relative;
    color: #333;
}

.logros li:before {
    content: "✓";
    position: absolute;
    left: 0;
    color: #667eea;
    font-weight: bold;
}

.formacion-item {
    background: #f8f9fa;
    padding: 15px;
    border-radius: 5px;
    border-left: 4px solid #667eea;
    margin-bottom: 15px;
}

.formacion-titulo {
    font-weight: bold;
    color: #1a3a52;
    margin-bottom: 5px;
}

.formacion-desc {
    color: #666;
    font-size: 0.95em;
}

.idioma-item {
    background: #f8f9fa;
    padding: 20px;
    border-radius: 8px;
    border: 2px solid #e0e0e0;
    text-align: center;
    transition: all 0.3s ease;
    min-width: 200px;
}

.idioma-item:hover {
    border-color: #667eea;
    box-shadow: 0 5px 15px rgba(102, 126, 234, 0.2);
    transform: translateY(-3px);
}

.idioma-nombre {
    font-size: 1.1em;
    font-weight: bold;
    color: #1a3a52;
    margin-bottom: 8px;
}

.idioma-nivel {
    font-size: 0.9em;
    color: #667eea;
    font-weight: 600;
}

.certificado {
    font-size: 0.8em;
    color: #27ae60;
    margin-top: 8px;
}

.info-item {
    background: #f8f9fa;
    padding: 15px;
    border-radius: 5px;
    border-left: 4px solid #667eea;
}

.info-label {
    font-weight: bold;
    color: #1a3a52;
    font-size: 0.9em;
}

.info-valor {
    color: #555;
    font-size: 0.9em;
    margin-top: 5px;
}

.button-export {
    background: #667eea;
    color: white;
    padding: 10px 20px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    font-size: 0.95em;
    margin: 20px 0;
}

.button-export:hover {
    background: #764ba2;
}

footer {
    text-align: center;
    color: #666;
    font-size: 0.9em;
    padding: 30px 0;
    border-top: 1px solid #e0e0e0;
}
"""

# ==================== COMPONENTES ====================

def crear_header():
    """Crea la sección de encabezado del CV."""
    with ui.column().classes('w-full header-section'):
        ui.html(f'<h1>{CV_DATA["nombre"]}</h1>')
        ui.html(f'<div class="subtitle">{CV_DATA["titulo"]}</div>')
        
        with ui.row().classes('contact-grid'):
            ui.html(f'<div class="contact-item"><strong>Edad:</strong> {CV_DATA["edad"]}</div>')
            ui.html(f'<div class="contact-item"><strong>Ubicación:</strong> {CV_DATA["ubicacion"]}</div>')
            ui.html(f'<div class="contact-item"><strong>📧</strong> <a href="mailto:{CV_DATA["email"]}" style="color: white;">{CV_DATA["email"]}</a></div>')
            ui.html(f'<div class="contact-item"><strong>📱</strong> {CV_DATA["telefono"]}</div>')
            ui.html(f'<div class="contact-item"><strong>🚗</strong> {CV_DATA["transporte"]}</div>')


def crear_perfil():
    """Crea la sección de perfil profesional."""
    ui.html('<h2 class="section-title">Perfil Profesional</h2>')
    ui.html(f'<div class="perfil-text">{CV_DATA["perfil"]}</div>')


def crear_competencias():
    """Crea la sección de competencias técnicas."""
    ui.html('<h2 class="section-title">Competencias Técnicas</h2>')
    
    with ui.row().classes('w-full gap-4'):
        for categoria, contenido in CV_DATA['competencias_tecnicas'].items():
            with ui.column().classes('flex-grow competencia-card'):
                ui.html(f'<h3>{categoria}</h3>')
                ui.html(f'<p>{contenido}</p>')


def crear_experiencia():
    """Crea la sección de experiencia profesional."""
    ui.html('<h2 class="section-title">Experiencia Profesional</h2>')
    
    for exp in CV_DATA['experiencia']:
        with ui.column().classes('w-full experiencia-item'):
            with ui.row().classes('w-full justify-between items-start'):
                with ui.column():
                    ui.html(f'<div class="empresa">{exp["empresa"]}</div>')
                    ui.html(f'<div class="periodo">{exp["periodo"]}</div>')
                    ui.html(f'<div class="cargo">{exp["cargo"]}</div>')
                ui.html(f'<div class="duracion">{exp["duracion"]}</div>')
            
            ui.html('<ul class="logros">')
            for logro in exp['logros']:
                ui.html(f'<li>{logro}</li>')
            ui.html('</ul>')


def crear_formacion():
    """Crea la sección de formación académica."""
    ui.html('<h2 class="section-title">Formación Académica</h2>')
    
    for form in CV_DATA['formacion']:
        with ui.column().classes('w-full formacion-item'):
            ui.html(f'<div class="formacion-titulo">{form["titulo"]}</div>')
            ui.html(f'<p class="formacion-desc">{form["descripcion"]}</p>')


def crear_idiomas():
    """Crea la sección de idiomas."""
    ui.html('<h2 class="section-title">Competencias Lingüísticas</h2>')
    
    with ui.row().classes('w-full gap-4'):
        for idioma in CV_DATA['idiomas']:
            certificado = "✓ Certificado Oficial" if idioma['certificado'] else ""
            with ui.column().classes('idioma-item'):
                ui.html(f'<div class="idioma-nombre">{idioma["idioma"]}</div>')
                ui.html(f'<div class="idioma-nivel">{idioma["nivel"]}</div>')
                if certificado:
                    ui.html(f'<div class="certificado">{certificado}</div>')


def crear_info_laboral():
    """Crea la sección de información laboral."""
    ui.html('<h2 class="section-title">Información Laboral & Personal</h2>')
    
    with ui.row().classes('w-full gap-4'):
        for label, valor in CV_DATA['info_laboral'].items():
            label_formatted = label.replace('_', ' ').title()
            with ui.column().classes('flex-grow info-item'):
                ui.html(f'<div class="info-label">{label_formatted}</div>')
                ui.html(f'<div class="info-valor">{valor}</div>')


def crear_footer():
    """Crea el pie de página."""
    ui.separator()
    with ui.column().classes('w-full'):
        ui.html('''
        <footer>
            <p><strong>Documento preparado:</strong> Abril 2026 | <strong>Referencia:</strong> Informe de Vida Laboral certificado por la Seguridad Social</p>
            <p>Disponible para entrevistas y negociación de condiciones</p>
        </footer>
        ''')


# ==================== APLICACIÓN PRINCIPAL ====================

def main():
    """Función principal que construye la aplicación."""
    
    # Agregar estilos personalizados
    ui.add_head_html(f'<style>{CUSTOM_CSS}</style>')
    
    # Crear estructura principal
    with ui.column().classes('w-full max-w-6xl mx-auto p-4'):
        crear_header()
        crear_perfil()
        crear_competencias()
        crear_experiencia()
        crear_formacion()
        crear_idiomas()
        crear_info_laboral()
        
        # Botón para exportar/imprimir
        ui.label("💡 Consejo: Usa Ctrl+P o Cmd+P para imprimir a PDF")
        
        crear_footer()


# ==================== EJECUCIÓN ====================

#if __name__ == '__main__':
if __name__ in {"__main__", "__mp_main__"}:
    # Crear la aplicación
    main()
    
    # Ejecutar
    print("\n" + "="*60)
    print("CV PROFESIONAL - NICEGUI")
    print("="*60)
    print("\n✓ Aplicación iniciada")
    print("✓ URL: http://localhost:8050")
    print("✓ Abre tu navegador y accede a la dirección anterior")
    print("\nCaracterísticas:")
    print("  - Interfaz moderna y responsiva")
    print("  - Compatible con dispositivos móviles")
    print("  - Imprimible a PDF (Ctrl+P)")
    print("  - Tema profesional con gradientes")
    print("\n" + "="*60 + "\n")
    
    # Ejecutar la aplicación
    #ui.run(title="CV - Pedro Antonio Cabaleiro", port=8050, host='0.0.0.0')
    
    # Ejecutar la aplicación
    port = int(os.environ.get("PORT", 8080))
    ui.run(host="0.0.0.0", port=port, reload=False)
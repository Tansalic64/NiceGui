"""
Curriculum Vitae interactivo con NiceGUI
Ejecutar: pip install nicegui && python cv_nicegui.py

El programa es una aplicación web de Curriculum Vitae interactivo construida con Python
y NiceGUI. Aquí está todo lo que hace, de arriba a abajo:

1. Tecnología y arranque
   Usa NiceGUI, una librería Python que levanta un servidor web interno (basado en FastAPI + 
   Starlette) y sirve una página HTML completamente desde código Python. Al ejecutarse, abre
   automáticamente el navegador en http://localhost:8080.

2. Datos simulados (estructuras Python)
   Antes de construir ninguna interfaz, el programa declara todos los contenidos del CV como
   diccionarios y listas Python:

   PERSONA — diccionario con nombre, título profesional, email, teléfono, ubicación, LinkedIn
             y GitHub, más un texto de resumen profesional.
   EXPERIENCIA — lista de 3 trabajos, cada uno con empresa, puesto, período y una lista de
                 logros/responsabilidades.
   EDUCACION — lista de 2 titulaciones universitarias con centro y años.
   HABILIDADES — diccionario agrupado por categoría: Lenguajes, Frameworks, Infraestructura y 
                 Datos, cada uno con una lista de tecnologías.
   IDIOMAS — lista de tuplas con idioma, nivel textual y porcentaje numérico (usado para las
             barras de progreso).
   CERTIFICACIONES — lista de 3 certificaciones técnicas con su año.


3. Estilos CSS globales
   Con ui.add_head_html(..., shared=True) inyecta en el <head> de la página:

   Fuentes de Google Fonts: Playfair Display (serif elegante, usada en títulos) y DM Sans
                            (sans-serif limpia, usada en el cuerpo).
   Variables CSS (--ink, --paper, --accent, etc.) que definen la paleta de colores consistente
                                                  en todo el diseño.
   Todos los estilos del layout, sidebar, tipografías, barras de idiomas, chips de habilidades,
   filas de certificaciones y diseño responsive.


4. Layout principal — dos columnas
   La función build_cv() construye un <div> con clase cv-shell que usa CSS Grid de dos columnas:
   260 px para la barra lateral izquierda y el resto para el contenido principal.

   Columna izquierda — Sidebar oscuro
   Fondo #1a1a2e (azul muy oscuro), texto claro. Contiene de arriba a abajo:
   Avatar con iniciales — un círculo con gradiente rojo-violeta que muestra las iniciales del
                          nombre ("EM"). No es una foto, sino un avatar generado dinámicamente
                          extrayendo la primera letra de cada palabra del nombre.
   Nombre y título en tipografía Playfair Display, con el título en rojo carmesí y letra espaciada.
   Contacto — cinco filas con icono emoji y dato: email, teléfono, ciudad, LinkedIn y GitHub.
   Habilidades — agrupadas por categoría. Cada tecnología aparece como un "chip" (pastilla con
                 borde sutil). Las categorías tienen su etiqueta en gris pequeño sobre los chips.
   Idiomas — cada idioma muestra nombre, nivel textual y una barra de progreso horizontal fina 
             en rojo cuyo ancho corresponde al porcentaje definido en los datos (100 %, 85 %, 55 %).

   Columna derecha — Contenido principal
   Fondo crema (#f5f0e8). Contiene secciones separadas por etiquetas en versalitas grises con
                          línea divisoria:
   Hero / Cabecera — el nombre a gran tamaño en Playfair Display (≈42 px), el título profesional
                     en rojo con letra espaciada, y una línea degradada que va de rojo a
                     transparente como separador visual.
   Perfil Profesional — párrafo de texto con el resumen de la candidata, tipografía cuerpo con
                        interlineado generoso.
   Experiencia — tres bloques, cada uno con puesto (en serif grande), empresa (en rojo), período
                 (alineado a la derecha) y una lista de logros con viñeta triangular ▸ en rojo.
   Educación — dos filas con título del grado, nombre del centro y período alineado a la derecha.
   Certificaciones — tres filas sobre fondo crema con borde izquierdo rojo carmesí, nombre de la
                     certificación y año.

5. Ruta y servidor

   python@ui.page("/")
   def index():
       ui.page_title("CV · Elena Martínez")
       build_cv()

   Define la ruta raíz / como una página NiceGUI. Cada vez que alguien accede, se llama a
   index(), que pone el título en la pestaña del navegador y construye todo el CV llamando a
   build_cv().

6. Diseño responsive
   Un media query CSS hace que en pantallas menores de 680 px el grid pase a una sola columna,
   apilando sidebar y contenido principal verticalmente, haciéndolo legible en móvil.

En resumen
Es un CV estático con datos hardcodeados que se presenta como una página web profesional de una
sola ruta, sin base de datos, sin formularios y sin JavaScript propio — todo el comportamiento visual se consigue con CSS puro y NiceGUI como capa de servidor Python.
"""

from nicegui import ui

# ── Datos simulados ──────────────────────────────────────────────────────────
"""
Este bloque define todos los datos del CV como estructuras de datos Python puras, sin ninguna
lógica ni interfaz. Es la "base de datos" del programa.

1. PERSONA — Diccionario con datos personales python

   PERSONA = { "nombre": "Elena Martínez Vidal", ... }
   
   Un diccionario (clave → valor) con 8 campos. Se accede a cada dato con PERSONA["nombre"],
   PERSONA["email"], etc. El campo "resumen" usa paréntesis para partir el texto largo en varias
   líneas sin saltos reales — Python las concatena automáticamente en una sola cadena.

2. EXPERIENCIA — Lista de diccionarios python

   EXPERIENCIA = [ { ... }, { ... }, { ... } ]

   Una lista que contiene 3 diccionarios, uno por cada trabajo. Cada diccionario tiene
   exactamente 4 claves:
  
    Clave                       Tipo              Contenido
   "empresa"                    string           Nombre de la empresa
   "puesto"                     string           Cargo desempeñado
   "periodo"                    string           Rango de años
   "descripcion"                lista de strings Logros y responsabilidades

   El campo "descripcion" es a su vez una lista de strings, lo que permite iterar sobre ella para
   generar los puntos ▸ de la interfaz con un simple for:
    
    for d in exp["descripcion"]:
        # genera un <li> por cada logro

   Los tres trabajos en orden cronológico inverso: el más reciente primero.

3. EDUCACION — Lista de diccionarios python

   EDUCACION = [ { ... }, { ... } ]

   Igual que EXPERIENCIA pero más simple: 2 diccionarios con solo 3 claves cada uno ("titulo",
   "centro", "periodo"). También en orden cronológico inverso: el máster (más reciente) antes que
   el grado.

4. HABILIDADES — Diccionario de listas python

   HABILIDADES = {
       "Lenguajes":       ["Python", "TypeScript", "Java", "Go", "SQL"],
       "Frameworks":      ["FastAPI", "Django", "Spring Boot", "React", "NestJS"],
       "Infraestructura": ["Docker", "Kubernetes", "AWS", "Terraform", "GitHub Actions"],
       "Datos":           ["PostgreSQL", "Redis", "Kafka", "Elasticsearch", "dbt"],
   }

   Un diccionario cuyas claves son categorías y cuyos valores son listas de strings. Esta
   estructura permite recorrerlo con .items() para generar grupos separados de chips en el
   sidebar:
    
    for categoria, items in HABILIDADES.items():
        # título de categoría → "Lenguajes"
        # chips → "Python", "TypeScript", ...

   Son 4 categorías × 5 tecnologías = 20 habilidades en total.

5. IDIOMAS — Lista de tuplas python

   IDIOMAS = [
       ("Español", "Nativo",        100),
       ("Inglés",  "C1 – Avanzado",  85),
       ("Francés", "B1 – Intermedio", 55),
   ]

   Una lista de tuplas de exactamente 3 elementos cada una. Se usa tupla en lugar de diccionario
   porque el orden de los campos es fijo y no cambia. Cada posición tiene un significado
   concreto:

    posición 0 → nombre del idioma (texto visible)
    posición 1 → nivel textual (texto visible)
    posición 2 → porcentaje numérico (controla el ancho de la barra CSS con width: 85%)

   El tercer valor es el más importante porque es el único dato numérico que se traduce directamente en un valor visual (la barra de progreso).

6. CERTIFICACIONES — Lista de tuplas python

    CERTIFICACIONES = [
         ("AWS Solutions Architect – Associate", "2023"),
         ("Google Cloud Professional Data Engineer", "2022"),
         ("Certified Kubernetes Administrator (CKA)", "2021"),
    ]

    Similar a IDIOMAS pero con solo 2 elementos por tupla: nombre de la certificación y año.
    También en orden cronológico inverso. Se itera con:

     for cert, year in CERTIFICACIONES:
          # cert → nombre completo
          # year → "2023"
    
    El desempaquetado directo cert, year es más limpio que acceder por índice [0] y [1].

    Por qué esta separación de datos e interfaz es buena práctica
    Toda la información está en el scope global del módulo, separada completamente de la función
    build_cv() que la consume. Esto significa que para cambiar el CV a otra persona solo hay que
    tocar este bloque, sin buscar nada dentro del código de la interfaz. Es el principio de 
    separación de datos y presentación, equivalente a lo que en aplicaciones más grandes se haría
    con una base de datos o un archivo JSON/YAML externo.
"""
PERSONA = {
    "nombre": "Elena Martínez Vidal",
    "titulo": "Ingeniera de Software Senior",
    "email": "elena.martinez@email.com",
    "telefono": "+34 612 345 678",
    "ubicacion": "Madrid, España",
    "linkedin": "linkedin.com/in/elenamartinez",
    "github": "github.com/elenav",
    "resumen": (
        "Ingeniera de software con más de 8 años de experiencia diseñando sistemas "
        "escalables y liderando equipos de desarrollo. Apasionada por la arquitectura "
        "limpia, el código mantenible y la entrega continua de valor. Experiencia "
        "sólida en backends distribuidos, APIs REST/GraphQL y pipelines de datos."
    ),
}

EXPERIENCIA = [
    {
        "empresa": "Telefónica Tech",
        "puesto": "Ingeniera de Software Senior",
        "periodo": "2021 – Presente",
        "descripcion": [
            "Lideré la migración de monolito a microservicios, reduciendo el tiempo de despliegue un 60 %.",
            "Diseñé la arquitectura de una plataforma IoT que procesa 2M eventos/día.",
            "Mentoricé a un equipo de 6 desarrolladores junior y mid-level.",
        ],
    },
    {
        "empresa": "Indra Sistemas",
        "puesto": "Desarrolladora Backend",
        "periodo": "2018 – 2021",
        "descripcion": [
            "Desarrollé APIs REST para el sistema de gestión ferroviaria de RENFE.",
            "Implementé pipelines de CI/CD con Jenkins y Docker, ahorrando 10 h/semana.",
            "Optimicé consultas SQL críticas mejorando el rendimiento un 40 %.",
        ],
    },
    {
        "empresa": "Startup Fintech – Monei",
        "puesto": "Desarrolladora Full-Stack",
        "periodo": "2016 – 2018",
        "descripcion": [
            "Construí el panel de administración con React y Django REST Framework.",
            "Integré pasarelas de pago (Stripe, Redsys) en la plataforma SaaS.",
            "Implementé autenticación OAuth2 y sistema de permisos granular.",
        ],
    },
]

EDUCACION = [
    {
        "titulo": "Máster en Ingeniería de Software",
        "centro": "Universidad Politécnica de Madrid",
        "periodo": "2015 – 2016",
    },
    {
        "titulo": "Grado en Ingeniería Informática",
        "centro": "Universidad Complutense de Madrid",
        "periodo": "2011 – 2015",
    },
]

HABILIDADES = {
    "Lenguajes": ["Python", "TypeScript", "Java", "Go", "SQL"],
    "Frameworks": ["FastAPI", "Django", "Spring Boot", "React", "NestJS"],
    "Infraestructura": ["Docker", "Kubernetes", "AWS", "Terraform", "GitHub Actions"],
    "Datos": ["PostgreSQL", "Redis", "Kafka", "Elasticsearch", "dbt"],
}

IDIOMAS = [
    ("Español", "Nativo", 100),
    ("Inglés", "C1 – Avanzado", 85),
    ("Francés", "B1 – Intermedio", 55),
]

CERTIFICACIONES = [
    ("AWS Solutions Architect – Associate", "2023"),
    ("Google Cloud Professional Data Engineer", "2022"),
    ("Certified Kubernetes Administrator (CKA)", "2021"),
]

# ── Estilos globales ─────────────────────────────────────────────────────────
"""
1. Carga de fuentes externas (Google Fonts)html
   
   <link rel="preconnect" href="https://fonts.googleapis.com">
   <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
   <link href="https://fonts.googleapis.com/css2?family=Playfair+Display...">
   
   Las tres etiquetas <link> hacen dos cosas distintas. Los dos preconnect le dicen al navegador
   que establezca conexión con los servidores de Google antes de que los necesite, acelerando la
   carga. El tercero descarga dos familias tipográficas: Playfair Display en pesos 400, 700 y 900
   (usada en títulos y nombres) y DM Sans en pesos 300, 400 y 500 (usada en el cuerpo de texto).

2. Variables CSS — Paleta de colores global

   css:root {
     --ink:    #1a1a2e;   /* azul muy oscuro, casi negro */
     --paper:  #f5f0e8;   /* blanco roto cálido, fondo principal */
     --cream:  #ede8dc;   /* crema más oscuro, fondo de certificaciones */
     --accent: #c0392b;   /* rojo carmesí, color de acento */
     --muted:  #7a7265;   /* marrón grisáceo, textos secundarios */
     --border: #cfc8b8;   /* beige, líneas divisorias */
   }

   Al definirlas en :root están disponibles en todo el documento con var(--nombre). Cambiar un
   solo valor aquí afectaría todo el diseño simultáneamente.

3. Reset universal

   css* { box-sizing: border-box; margin: 0; padding: 0; }

   Elimina los márgenes y rellenos que los navegadores aplican por defecto a todos los elementos,
   y hace que el tamaño de los elementos incluya el borde y el padding en su ancho total.

4. Estilo del body — Fondo general

   cssbody {
     background: #d6d0c4;        /* gris topo, visible alrededor del CV */
     font-family: 'DM Sans';     /* fuente por defecto en todo el documento */
     color: var(--ink);          /* texto oscuro por defecto */
     min-height: 100vh;          /* ocupa al menos toda la pantalla */
     padding: 40px 16px;         /* espacio alrededor del CV */
     }

   El gris #d6d0c4 es el "escritorio" sobre el que flota la tarjeta del CV.

5. .cv-shell — El contenedor principal del CV

    css.cv-shell {
      max-width: 900px;
      margin: 0 auto;                         /* centrado horizontal */
      background: var(--paper);
      box-shadow: 0 20px 60px rgba(0,0,0,.25), 0 4px 12px rgba(0,0,0,.15);
      display: grid;
      grid-template-columns: 260px 1fr;       /* dos columnas */
    }
   
   Crea el rectángulo principal del CV centrado en pantalla, con dos capas de sombra para dar
   efecto de papel flotando sobre el escritorio, y divide el interior en dos columnas: 260 px
   fija para la barra lateral y el resto del ancho para el contenido.

6. .sidebar — Barra lateral izquierda

   css.sidebar {
     background: var(--ink);     /* fondo azul muy oscuro */
     color: #e8e2d8;             /* texto crema claro */
     padding: 48px 28px;
     display: flex;
     flex-direction: column;
     gap: 36px;                  /* espacio entre secciones */
   }

   Columna vertical con fondo oscuro que contrasta con el área principal clara.

7. .avatar-ring — El círculo con iniciales
   
   css.avatar-ring {
     width: 110px; height: 110px;
     border-radius: 50%;                                      /* círculo perfecto */
     border: 3px solid var(--accent);                         /* borde rojo */
     background: linear-gradient(135deg, #c0392b, #8e24aa);  /* degradado rojo→violeta */
     display: flex; align-items: center; justify-content: center;
     font-family: 'Playfair Display', serif;
     font-size: 42px; font-weight: 900;
     color: #fff;
     letter-spacing: -2px;
   }

   Un div cuadrado convertido en círculo con border-radius: 50%, relleno con degradado diagonal y las iniciales centradas en tipografía grande y negrita.

8. Tipografías del sidebar

   .s-name — nombre completo en Playfair Display blanco, 19 px, centrado.
   .s-title — título profesional en rojo carmesí, 11 px, todo en mayúsculas con letra muy
              espaciada (letter-spacing: 2px).
   .s-section-label — etiquetas de sección ("Contacto", "Habilidades"...) en rojo, 9 px, mayúsculas,
                      con línea roja semitransparente debajo.

9. .contact-row y .contact-icon — Filas de contacto
   
   Cada fila es un flexbox horizontal con el icono emoji a la izquierda (en rojo) y el texto a
   la derecha. word-break: break-all evita que emails o URLs largas se salgan del contenedor.

10. .skill-chip — Pastillas de habilidades

    css.skill-chip {
      display: inline-block;
      background: rgba(255,255,255,.08);   /* fondo blanco muy transparente */
      border: 1px solid rgba(255,255,255,.12);
      border-radius: 3px;
      padding: 3px 8px;
      font-size: 11px;
      color: #d8d0c4;
    }
    
    Pequeñas etiquetas con fondo casi invisible y borde sutil que flotan sobre el fondo oscuro del sidebar.

11. Barras de idiomas

    Tres clases trabajan juntas para dibujar la barra de progreso de cada idioma:

    .lang-bar-bg — la pista gris completa (100 % de ancho, 3 px de alto).
    .lang-bar-fill — el relleno rojo cuyo ancho se define inline en el HTML con el porcentaje del
                     dato. Tiene transition: width .8s ease para que anime suavemente al cargar.
    .lang-label y .lang-level — texto del nombre e nivel respectivamente.

12. Área principal .main

    css.main {
      padding: 48px 40px;
      display: flex;
      flex-direction: column;
      gap: 36px;
    }

    Columna vertical con generoso padding interno y espacio uniforme entre cada sección del CV.

13. Hero — nombre y título grandes

.main-name — nombre a 42 px en Playfair Display negrita, interletraje negativo para compactar el
             display grande.
.main-title — profesión en rojo, versalitas espaciadas, 13 px.
.hero-line — línea de 3 px con degradado de rojo a transparente, actúa como separador decorativo.


14. Secciones de contenido

.m-section-label — etiquetas de sección ("Experiencia", "Educación"...) en gris, 9 px,
                   mayúsculas, con línea beige debajo.
.resumen-text — párrafo de perfil con interlineado 1.75 para buena legibilidad.

15. Bloques de experiencia

    .exp-item — contenedor de cada trabajo con margen inferior.
    .exp-header — flexbox que pone el puesto a la izquierda y el período a la derecha,
                  con flex-wrap para móvil.
    .exp-puesto — título del puesto en Playfair Display 17 px.
    .exp-empresa — nombre de empresa en rojo pequeño.
    .exp-lista li — cada logro tiene padding izquierdo de 16 px y un pseudo-elemento ::before
                    con el triángulo ▸ en rojo posicionado absolutamente.


16. Educación y certificaciones

    .edu-item — flexbox que separa título/centro a la izquierda y el período a la derecha.
    .cert-row — fila con fondo crema y borde izquierdo rojo de 3 px como acento visual, que actúa
                como una línea de timeline lateral.

17. Diseño responsive

    css@media (max-width: 680px) {
      .cv-shell { grid-template-columns: 1fr; }  /* una sola columna */
      .main-name { font-size: 32px; }            /* nombre más pequeño */
    }

    En pantallas menores de 680 px, el grid de dos columnas colapsa a una sola, apilando sidebar
    y contenido verticalmente para que el CV sea legible en móvil.   

"""   
ui.add_head_html("""
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700;900&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet">

<style>
  :root {
    --ink:      #1a1a2e;
    --paper:    #f5f0e8;
    --cream:    #ede8dc;
    --accent:   #c0392b;
    --muted:    #7a7265;
    --border:   #cfc8b8;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }

  body {
    background: #d6d0c4;
    font-family: 'DM Sans', sans-serif;
    color: var(--ink);
    min-height: 100vh;
    padding: 40px 16px;
  }

  .cv-shell {
    max-width: 900px;
    margin: 0 auto;
    background: var(--paper);
    box-shadow: 0 20px 60px rgba(0,0,0,.25), 0 4px 12px rgba(0,0,0,.15);
    display: grid;
    grid-template-columns: 260px 1fr;
  }

  /* ── SIDEBAR ── */
  .sidebar {
    background: var(--ink);
    color: #e8e2d8;
    padding: 48px 28px;
    display: flex;
    flex-direction: column;
    gap: 36px;
  }

  .avatar-ring {
    width: 110px; height: 110px;
    border-radius: 50%;
    border: 3px solid var(--accent);
    overflow: hidden;
    margin: 0 auto;
    background: linear-gradient(135deg, #c0392b 0%, #8e24aa 100%);
    display: flex; align-items: center; justify-content: center;
    font-family: 'Playfair Display', serif;
    font-size: 42px;
    font-weight: 900;
    color: #fff;
    letter-spacing: -2px;
    flex-shrink: 0;
  }

  .s-name {
    font-family: 'Playfair Display', serif;
    font-size: 19px;
    font-weight: 700;
    color: #fff;
    text-align: center;
    line-height: 1.25;
  }

  .s-title {
    font-size: 11px;
    font-weight: 500;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--accent);
    text-align: center;
    margin-top: 4px;
  }

  .s-section-label {
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--accent);
    border-bottom: 1px solid rgba(192,57,43,.4);
    padding-bottom: 6px;
    margin-bottom: 12px;
  }

  .contact-row {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    font-size: 12.5px;
    color: #c8c0b4;
    line-height: 1.4;
    word-break: break-all;
  }

  .contact-icon {
    font-size: 14px;
    margin-top: 1px;
    flex-shrink: 0;
    color: var(--accent);
  }

  .skill-chip {
    display: inline-block;
    background: rgba(255,255,255,.08);
    border: 1px solid rgba(255,255,255,.12);
    border-radius: 3px;
    padding: 3px 8px;
    font-size: 11px;
    color: #d8d0c4;
    margin: 2px 2px 2px 0;
  }

  .lang-bar-bg {
    height: 3px;
    background: rgba(255,255,255,.12);
    border-radius: 2px;
    margin-top: 4px;
  }
  .lang-bar-fill {
    height: 3px;
    background: var(--accent);
    border-radius: 2px;
    transition: width .8s ease;
  }
  .lang-label { font-size: 12px; color: #c8c0b4; }
  .lang-level { font-size: 10px; color: var(--muted); color: rgba(200,192,180,.6); }

  /* ── MAIN ── */
  .main {
    padding: 48px 40px;
    display: flex;
    flex-direction: column;
    gap: 36px;
  }

  .main-name {
    font-family: 'Playfair Display', serif;
    font-size: 42px;
    font-weight: 900;
    color: var(--ink);
    line-height: 1;
    letter-spacing: -1px;
  }
  .main-title {
    font-size: 13px;
    font-weight: 500;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--accent);
    margin-top: 6px;
  }
  .hero-line {
    height: 3px;
    background: linear-gradient(90deg, var(--accent) 0%, transparent 100%);
    margin-top: 16px;
  }

  .m-section-label {
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--muted);
    border-bottom: 1px solid var(--border);
    padding-bottom: 6px;
    margin-bottom: 18px;
  }

  .resumen-text {
    font-size: 14px;
    line-height: 1.75;
    color: #3a3530;
  }

  /* Experiencia */
  .exp-item { margin-bottom: 24px; }
  .exp-header { display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; gap: 4px; }
  .exp-puesto {
    font-family: 'Playfair Display', serif;
    font-size: 17px;
    font-weight: 700;
    color: var(--ink);
  }
  .exp-periodo {
    font-size: 11px;
    color: var(--muted);
    font-weight: 500;
    white-space: nowrap;
  }
  .exp-empresa {
    font-size: 12px;
    font-weight: 500;
    color: var(--accent);
    letter-spacing: .5px;
    margin: 2px 0 8px;
  }
  .exp-lista { padding-left: 0; list-style: none; }
  .exp-lista li {
    font-size: 13px;
    color: #4a4540;
    line-height: 1.65;
    padding: 3px 0 3px 16px;
    position: relative;
  }
  .exp-lista li::before {
    content: '▸';
    position: absolute;
    left: 0;
    color: var(--accent);
    font-size: 10px;
    top: 5px;
  }

  /* Educación */
  .edu-item { display: flex; justify-content: space-between; align-items: flex-start; gap: 12px; margin-bottom: 14px; }
  .edu-titulo {
    font-size: 14px;
    font-weight: 600;
    color: var(--ink);
  }
  .edu-centro { font-size: 12px; color: var(--muted); margin-top: 2px; }
  .edu-periodo { font-size: 11px; color: var(--muted); white-space: nowrap; flex-shrink: 0; }

  /* Certificaciones */
  .cert-row {
    display: flex; justify-content: space-between; align-items: center;
    padding: 8px 12px;
    background: var(--cream);
    border-left: 3px solid var(--accent);
    margin-bottom: 8px;
    font-size: 13px;
  }
  .cert-year { font-size: 11px; color: var(--muted); }

  @media (max-width: 680px) {
    .cv-shell { grid-template-columns: 1fr; }
    .main-name { font-size: 32px; }
  }
</style>
""", shared=True)


def build_cv():
    with ui.element("div").classes("cv-shell"):

        # ── SIDEBAR ──────────────────────────────────────────────────────────
        with ui.element("div").classes("sidebar"):

            # Avatar + nombre
            initials = "".join(p[0] for p in PERSONA["nombre"].split()[:2])
            with ui.element("div").classes("avatar-ring"):
                ui.html(initials)
            with ui.element("div"):
                ui.html(f'<div class="s-name">{PERSONA["nombre"]}</div>')
                ui.html(f'<div class="s-title">{PERSONA["titulo"]}</div>')

            # Contacto
            with ui.element("div"):
                ui.html('<div class="s-section-label">Contacto</div>')
                for icon, value in [
                    ("📧", PERSONA["email"]),
                    ("📱", PERSONA["telefono"]),
                    ("📍", PERSONA["ubicacion"]),
                    ("🔗", PERSONA["linkedin"]),
                    ("💻", PERSONA["github"]),
                ]:
                    with ui.element("div").classes("contact-row"):
                        ui.html(f'<span class="contact-icon">{icon}</span>')
                        ui.html(f'<span>{value}</span>')

            # Habilidades
            with ui.element("div"):
                ui.html('<div class="s-section-label">Habilidades</div>')
                for categoria, items in HABILIDADES.items():
                    ui.html(f'<div style="font-size:10px;color:#a09888;letter-spacing:1px;margin:10px 0 5px">{categoria.upper()}</div>')
                    chips_html = "".join(f'<span class="skill-chip">{s}</span>' for s in items)
                    ui.html(f'<div>{chips_html}</div>')

            # Idiomas
            with ui.element("div"):
                ui.html('<div class="s-section-label">Idiomas</div>')
                for lang, level, pct in IDIOMAS:
                    ui.html(f'''
                    <div style="margin-bottom:10px">
                      <div style="display:flex;justify-content:space-between;margin-bottom:2px">
                        <span class="lang-label">{lang}</span>
                        <span class="lang-level">{level}</span>
                      </div>
                      <div class="lang-bar-bg">
                        <div class="lang-bar-fill" style="width:{pct}%"></div>
                      </div>
                    </div>''')

        # ── MAIN ─────────────────────────────────────────────────────────────
        with ui.element("div").classes("main"):

            # Hero
            with ui.element("div"):
                ui.html(f'<div class="main-name">{PERSONA["nombre"].split()[0]}<br>{" ".join(PERSONA["nombre"].split()[1:])}</div>')
                ui.html(f'<div class="main-title">{PERSONA["titulo"]}</div>')
                ui.html('<div class="hero-line"></div>')

            # Resumen
            with ui.element("div"):
                ui.html('<div class="m-section-label">Perfil Profesional</div>')
                ui.html(f'<p class="resumen-text">{PERSONA["resumen"]}</p>')

            # Experiencia
            with ui.element("div"):
                ui.html('<div class="m-section-label">Experiencia</div>')
                for exp in EXPERIENCIA:
                    with ui.element("div").classes("exp-item"):
                        ui.html(f'''
                        <div class="exp-header">
                          <span class="exp-puesto">{exp["puesto"]}</span>
                          <span class="exp-periodo">{exp["periodo"]}</span>
                        </div>
                        <div class="exp-empresa">{exp["empresa"]}</div>
                        <ul class="exp-lista">
                          {"".join(f"<li>{d}</li>" for d in exp["descripcion"])}
                        </ul>''')

            # Educación
            with ui.element("div"):
                ui.html('<div class="m-section-label">Educación</div>')
                for edu in EDUCACION:
                    ui.html(f'''
                    <div class="edu-item">
                      <div>
                        <div class="edu-titulo">{edu["titulo"]}</div>
                        <div class="edu-centro">{edu["centro"]}</div>
                      </div>
                      <div class="edu-periodo">{edu["periodo"]}</div>
                    </div>''')

            # Certificaciones
            with ui.element("div"):
                ui.html('<div class="m-section-label">Certificaciones</div>')
                for cert, year in CERTIFICACIONES:
                    ui.html(f'''
                    <div class="cert-row">
                      <span>{cert}</span>
                      <span class="cert-year">{year}</span>
                    </div>''')


# ── Página ───────────────────────────────────────────────────────────────────
@ui.page("/")
def index():
    ui.page_title("CV · Elena Martínez")
    build_cv()


ui.run(
    title="Curriculum Vitae",
    port=8080,
    reload=False,
    show=True,
)
